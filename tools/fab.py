#!/usr/bin/env python3
"""Build the fabrication outputs for one board in hardware/.

    tools/fab.py eval-rigid                 # work in progress -> hardware/eval-rigid/fab/wip/
    tools/fab.py eval-rigid --release v0.1  # release -> hardware/eval-rigid/fab/v0.1/

Outputs (WIP files have no revision in their names, so paths stay stable):

    fab/<wip|vX.Y>/
        BUILD.txt                     git commit, dirty flag, KiCad version, check results
        <name>[-rev]-schematic.pdf
        reports/erc.json, drc.json
        bom/<name>[-rev]-bom.csv           every part, grouped, all fields
        bom/<name>[-rev]-bom-jlc.csv       JLC upload: Comment, Designator, Footprint, LCSC Part #
        bom/<name>[-rev]-bom-not-jlc.csv   parts with a PN but no JLC_PN (global sourcing or consigned)
        gerbers/                           Gerbers, Excellon drill files and drill maps
        <name>[-rev]-gerbers.zip           what you upload to the fab
        assembly/<name>[-rev]-pos.csv      KiCad position file, both sides
        assembly/<name>[-rev]-cpl-jlc.csv  JLC upload: Designator, Mid X, Mid Y, Layer, Rotation
        3d/<name>[-rev].step

WIP: fab/wip/ is wiped and rebuilt; ERC/DRC errors are reported but don't stop the build
(use --strict to make them fatal). Release: the git tree must be clean, HEAD must carry the tag
<board>-<rev>, fab/<rev>/ must not exist yet, and any ERC or DRC error stops the build.

Python 3.8+, standard library only. Needs KiCad 10's kicad-cli: found from $KICAD_CLI, then
PATH, then the macOS app bundle.
"""
import argparse
import csv
import datetime
import os
import re
import shutil
import subprocess
import sys
import zipfile
from collections import OrderedDict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MAC_CLI = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"

# Fields read from the schematic for the BOMs. ${DNP} is KiCad's virtual DNP field.
BOM_FIELDS = ["Reference", "Value", "Footprint", "PN", "JLC_PN", "Description", "Function", "${DNP}"]

# Rotation corrections for JLC's CPL, for footprints whose library zero differs from JLC's.
# One line per footprint name pattern (regex on the name without library), degrees added.
# Check JLC's placement preview after upload and add entries as needed.
JLC_ROTATION_FILE = REPO / "tools" / "jlc_rotations.csv"


def die(msg):
    sys.exit("fab: " + msg)


def find_cli():
    for c in (os.environ.get("KICAD_CLI"), shutil.which("kicad-cli"), MAC_CLI):
        if c and Path(c).exists():
            return c
    die("kicad-cli not found. Set KICAD_CLI to its path.")


def run(cmd, ok_codes=(0,)):
    print("  $ " + " ".join(_q(c) for c in cmd))
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    if p.returncode not in ok_codes:
        print(p.stdout)
        die("command failed with exit code %d" % p.returncode)
    return p


def _q(s):
    return s if re.fullmatch(r"[\w@%+=:,./-]+", s) else "'" + s.replace("'", "'\\''") + "'"


def git(*args):
    return subprocess.run(["git", "-C", str(REPO)] + list(args), stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, universal_newlines=True).stdout.strip()


def copper_layers(pcb_text):
    inner = sorted(set(re.findall(r'"(In\d+\.Cu)"', pcb_text)), key=lambda s: int(s[2:-3]))
    return ["F.Cu"] + inner + ["B.Cu"]


def count_violations(report):
    """Count error-severity items in a KiCad ERC/DRC JSON report."""
    import json
    try:
        data = json.loads(Path(report).read_text())
    except (OSError, ValueError):
        return None
    n = 0
    def walk(o):
        nonlocal n
        if isinstance(o, dict):
            if o.get("severity") == "error" and ("description" in o or "type" in o):
                n += 1
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(data)
    return n


def strip_lib(fp):
    return fp.split(":", 1)[1] if ":" in fp else fp


def is_dnp(v):
    return v.strip().lower() in ("dnp", "yes", "true", "1", "x")


def ref_key(ref):
    m = re.match(r"([A-Za-z_#]+)(\d+)", ref)
    return (m.group(1), int(m.group(2))) if m else (ref, 0)


def build_boms(raw_csv, bom_dir, prefix):
    """From one row per symbol, write the full, JLC and not-at-JLC BOMs.

    Returns the refs with a JLC_PN, the refs with only a PN (placed by JLC from global sourcing
    or consigned stock), the not-at-JLC rows, and the refs with no PN at all (test points,
    holes, fiducials, solder jumpers), which stay out of both upload files."""
    with open(raw_csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        die("BOM export is empty")
    dnp_col = next((k for k in rows[0] if k.upper() in ("DNP", "${DNP}")), None)

    groups = OrderedDict()
    for r in rows:
        dnp = is_dnp(r.get(dnp_col, "")) if dnp_col else False
        key = (r["Value"], strip_lib(r["Footprint"]), r.get("PN", ""), r.get("JLC_PN", ""), dnp)
        g = groups.setdefault(key, {"refs": [], "desc": r.get("Description", ""), "fn": []})
        if r.get("Function") and r["Function"] not in g["fn"]:
            g["fn"].append(r["Function"])
        g["refs"].append(r["Reference"])

    def refs(g):
        return ",".join(sorted(g["refs"], key=ref_key))

    ordered = sorted(groups.items(), key=lambda kv: ref_key(sorted(kv[1]["refs"], key=ref_key)[0]))

    with open(bom_dir / (prefix + "-bom.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Qty", "References", "Value", "Footprint", "PN", "JLC_PN", "DNP", "Description",
                    "Function"])
        for (val, fp, pn, jlc, dnp), g in ordered:
            w.writerow([len(g["refs"]), refs(g), val, fp, pn, jlc, "DNP" if dnp else "", g["desc"],
                        "; ".join(g["fn"])])

    jlc_refs, own_refs, not_jlc, skipped = set(), set(), [], []
    with open(bom_dir / (prefix + "-bom-jlc.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
        for (val, fp, pn, jlc, dnp), g in ordered:
            if dnp:
                continue
            if jlc:
                w.writerow([val, refs(g), fp, jlc])
                jlc_refs.update(g["refs"])
            elif pn:
                not_jlc.append((len(g["refs"]), refs(g), val, fp, pn))
                own_refs.update(g["refs"])
            else:
                skipped.append(refs(g))
    with open(bom_dir / (prefix + "-bom-not-jlc.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Qty", "References", "Value", "Footprint", "PN"])
        w.writerows(not_jlc)
    return jlc_refs, own_refs, not_jlc, skipped


def load_rotations():
    rules = []
    if JLC_ROTATION_FILE.exists():
        with open(JLC_ROTATION_FILE, newline="", encoding="utf-8") as f:
            for r in csv.reader(l for l in f if l.strip() and not l.lstrip().startswith("#")):
                if len(r) >= 2 and r[0] != "pattern":
                    rules.append((re.compile(r[0]), float(r[1])))
    return rules


def build_cpl(pos_csv, out_csv, refs):
    rules = load_rotations()
    with open(pos_csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    n = 0
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        for r in sorted(rows, key=lambda r: ref_key(r["Ref"])):
            if r["Ref"] not in refs:
                continue
            rot = float(r["Rot"])
            for pat, delta in rules:
                if pat.search(r["Package"]):
                    rot += delta
                    break
            rot %= 360
            layer = "Top" if r["Side"].strip().lower() in ("top", "front") else "Bottom"
            w.writerow([r["Ref"], "%smm" % r["PosX"], "%smm" % r["PosY"], layer,
                        ("%.2f" % rot).rstrip("0").rstrip(".")])
            n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description="Build fab outputs for a board in hardware/.")
    ap.add_argument("board", help="board folder under hardware/, e.g. eval-rigid")
    ap.add_argument("--release", metavar="REV", help="release revision, e.g. v0.1")
    ap.add_argument("--strict", action="store_true", help="WIP: stop on ERC/DRC errors too")
    ap.add_argument("--allow-untagged", action="store_true",
                    help="release: don't require the <board>-<rev> git tag on HEAD")
    ap.add_argument("--skip-checks", action="store_true", help="WIP only: skip ERC and DRC")
    a = ap.parse_args()

    bdir = REPO / "hardware" / a.board
    pros = sorted(bdir.glob("*.kicad_pro"))
    if len(pros) != 1:
        die("expected one .kicad_pro in %s, found %d" % (bdir, len(pros)))
    name = pros[0].stem
    sch, pcb = bdir / (name + ".kicad_sch"), bdir / (name + ".kicad_pcb")
    for f in (sch, pcb):
        if not f.exists():
            die("missing " + str(f))
    if list(bdir.glob("*.lck")) or list(bdir.glob("~*.lck")):
        print("fab: warning: KiCad has this project open; unsaved edits are not included")

    commit = git("rev-parse", "--short=10", "HEAD") or "unknown"
    dirty = bool(git("status", "--porcelain", "--", "hardware"))
    if a.release:
        if a.skip_checks:
            die("--skip-checks is for WIP builds only")
        if not re.fullmatch(r"v\d+\.\d+(\.\d+)?", a.release):
            die("release revision must look like v0.1")
        if dirty:
            die("hardware/ has uncommitted changes; commit them before a release")
        tag = "%s-%s" % (a.board, a.release)
        if not a.allow_untagged and tag not in git("tag", "--points-at", "HEAD").split():
            die("HEAD is not tagged %s (git tag %s), or pass --allow-untagged" % (tag, tag))
        out = bdir / "fab" / a.release
        if out.exists():
            die("%s already exists; releases are never rebuilt" % out.relative_to(REPO))
        prefix, stamp = "%s-%s" % (name, a.release), a.release
    else:
        out = bdir / "fab" / "wip"
        if out.exists():
            shutil.rmtree(out)
        prefix = name
        stamp = "WIP %s%s" % (commit, "+dirty" if dirty else "")

    cli = find_cli()
    kver = run([cli, "version"]).stdout.strip()
    try:
        build(a, cli, kver, name, sch, pcb, out, prefix, stamp, commit, dirty)
    except SystemExit:
        if a.release and out.exists():
            shutil.rmtree(out)  # never leave a half-built release behind
        raise


def build(a, cli, kver, name, sch, pcb, out, prefix, stamp, commit, dirty):
    var = ["--define-var", "FAB_STAMP=" + stamp]
    reports, bom_dir, gdir, adir, sdir = (out / d for d in ("reports", "bom", "gerbers", "assembly", "3d"))
    for d in (reports, bom_dir, gdir, adir, sdir):
        d.mkdir(parents=True)
    print("fab: %s -> %s" % (name, out.relative_to(REPO)))

    # ---- checks ----
    checks = {}
    if not a.skip_checks:
        for kind, cmd in (
            ("ERC", [cli, "sch", "erc", "--format", "json", "--severity-error", "--exit-code-violations",
                     "-o", str(reports / "erc.json")] + var + [str(sch)]),
            ("DRC", [cli, "pcb", "drc", "--format", "json", "--schematic-parity", "--refill-zones",
                     "--severity-error", "--exit-code-violations",
                     "-o", str(reports / "drc.json")] + var + [str(pcb)]),
        ):
            p = run(cmd, ok_codes=(0, 5))
            n = count_violations(reports / (kind.lower() + ".json"))
            checks[kind] = "pass" if p.returncode == 0 else "%s errors" % (n if n is not None else "some")
            print("  %s: %s" % (kind, checks[kind]))
        failed = [k for k, v in checks.items() if v != "pass"]
        if failed and (a.release or a.strict):
            where = reports
            if a.release:  # the release folder is removed on failure; keep the reports
                where = out.parent / "release-check"
                if where.exists():
                    shutil.rmtree(where)
                shutil.copytree(reports, where)
            die("%s failed; see %s" % (" and ".join(failed), where.relative_to(REPO)))

    # ---- schematic PDF ----
    run([cli, "sch", "export", "pdf", "-o", str(out / (prefix + "-schematic.pdf"))] + var + [str(sch)])

    # ---- BOMs ----
    raw = bom_dir / "_raw.csv"
    run([cli, "sch", "export", "bom", "-o", str(raw), "--fields", ",".join(BOM_FIELDS),
         "--labels", ",".join(f.strip("${}") for f in BOM_FIELDS),
         "--group-by", "Reference", "--ref-range-delimiter", "", str(sch)])
    jlc_refs, own_refs, not_jlc, skipped = build_boms(raw, bom_dir, prefix)
    raw.unlink()

    # ---- Gerbers, drill, zip ----
    layers = copper_layers(pcb.read_text(encoding="utf-8")) + [
        "F.Paste", "B.Paste", "F.SilkS", "B.SilkS", "F.Mask", "B.Mask", "Edge.Cuts"]
    run([cli, "pcb", "export", "gerbers", "-o", str(gdir) + os.sep, "--layers", ",".join(layers)]
        + var + [str(pcb)])
    run([cli, "pcb", "export", "drill", "-o", str(gdir) + os.sep, "--format", "excellon",
         "--drill-origin", "absolute", "--excellon-units", "mm", "--excellon-separate-th",
         "--generate-map", "--map-format", "gerberx2", str(pcb)])
    with zipfile.ZipFile(out / (prefix + "-gerbers.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(gdir.iterdir()):
            z.write(f, f.name)

    # ---- placement ----
    pos = adir / (prefix + "-pos.csv")
    run([cli, "pcb", "export", "pos", "-o", str(pos), "--side", "both", "--format", "csv",
         "--units", "mm", "--exclude-dnp", str(pcb)])
    placed = build_cpl(pos, adir / (prefix + "-cpl-jlc.csv"), jlc_refs | own_refs)

    # ---- 3D ----
    run([cli, "pcb", "export", "step", "-o", str(sdir / (prefix + ".step")), "--force",
         "--subst-models", "--no-dnp"] + var + [str(pcb)])

    # ---- BUILD.txt ----
    lines = [
        "board:        %s (%s)" % (a.board, name),
        "build:        %s" % (a.release or "wip"),
        "commit:       %s%s" % (commit, "  (uncommitted changes in hardware/)" if dirty else ""),
        "built:        %s UTC" % datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M"),
        "kicad-cli:    %s" % kver,
        "ERC:          %s" % checks.get("ERC", "skipped"),
        "DRC:          %s" % checks.get("DRC", "skipped"),
        "JLC BOM:      %d parts with a JLC_PN, %d with a PN only (CPL rows: %d)"
        % (len(jlc_refs), len(own_refs), placed),
        "Not at JLC:   %s" % ("; ".join("%s %s" % (r[4], r[1]) for r in not_jlc) or "none"),
        "No PN (not in JLC BOM): %s" % (", ".join(skipped) or "none"),
    ]
    (out / "BUILD.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n" + "\n".join(lines))


if __name__ == "__main__":
    main()
