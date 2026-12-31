# Web app

Sets the earring's glitter patterns from a phone, over Web Bluetooth. The logo's QR code opens it.

| File | Purpose |
|---|---|
| `index.html`, `app.js` | The app, at `earthlord.github.io/minchu`. For now: says whether this browser can use Bluetooth and what to do if not, turns on the torch, and scans for Minchus |
| `platform.js` | Names the OS and browser, for the advice text |
| `ble.js` | All Web Bluetooth calls. Protocol: [docs/ble-protocol.md](../docs/ble-protocol.md) |
| `torch.js` | Turns the phone's torch on and off, through the camera |
| `https.js` | Moves visitors from HTTP to HTTPS, which Bluetooth and the camera need |
| `icon.svg` | Copy of `assets/logo/minchu-mark-color-on-dark.svg`: only this folder is published |

## Browsers

| Phone | Browser | Bluetooth |
|---|---|---|
| Android | Chrome | Yes |
| iPhone | Safari, Chrome | No |
| iPhone | Bluefy (free app) | Yes |

## Run it

| Where | How |
|---|---|
| On this computer | `python3 -m http.server -d web`, then open `http://localhost:8000` |
| On a phone | Use the published site. A phone opening the computer's IP address gets no Bluetooth or torch, because that isn't HTTPS |

## Publish

A push to `main` that changes `web/` publishes it
([pages.yml](../.github/workflows/pages.yml)).

- **The repository name must be `minchu`, all lower case.** It becomes the path of the address, the
  path is case-sensitive, and the QR code has it in lower case.
- **Use relative links** (`./app.js`, not `/app.js`), because the site lives under `/minchu/`.
- **No custom domain on the `earthlord.github.io` repository.** GitHub would redirect this site to that
  domain too, and the QR code would then depend on it.
