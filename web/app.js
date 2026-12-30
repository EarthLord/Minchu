import { bleSupported, bluetoothOn, scan } from "./ble.js";
import { detectPlatform } from "./platform.js";

const $ = (id) => document.getElementById(id);
const { os, browser } = detectPlatform();

const isApple = os === "iPhone" || os === "iPad";

function describe() {
  if (!os || !browser) return "This browser isn't one the page recognises.";
  const device = isApple ? `an ${os}` : os === "Mac" ? "a Mac" : os;
  // Bluefy and similar browsers look like Safari by name, so naming the browser would mislead.
  if (isApple && bleSupported()) return `You're on ${device}.`;
  return `You're using ${browser} on ${device}.`;
}

function advice() {
  if (!isSecureContext) return "Bluetooth only works on a secure page. Open this one with https:// in front.";
  if (isApple) {
    return `Safari and Chrome can't use Bluetooth on an ${os}. Install the free Bluefy app, then open earthlord.github.io/minchu in it.`;
  }
  if (os === "Linux") {
    return "Bluetooth is off by default in Linux browsers. In Chrome, turn on chrome://flags/#enable-experimental-web-platform-features, or use an Android phone.";
  }
  if (browser === "Chrome") return "This version can't use Bluetooth. Update Chrome, then open this page again.";
  if (os === "Android") return "It can't use Bluetooth. Open this page in Chrome.";
  if (os) return "It can't use Bluetooth. Open this page in Chrome or Edge.";
  return "It can't use Bluetooth. Use Chrome on Android or a computer, or the Bluefy app on an iPhone.";
}

async function onScan() {
  $("scan").disabled = true;
  $("result").textContent = "";
  try {
    const device = await scan();
    $("result").textContent = `You picked ${device.name || "a device with no name"}.`;
  } catch (error) {
    // Browsers use this one error for both "closed the list" and "found nothing".
    $("result").textContent =
      error.name === "NotFoundError"
        ? "No Minchu picked. If the list was empty, keep the phone's torch shining on the earring and scan again."
        : `The scan didn't start: ${error.message}`;
  }
  $("scan").disabled = false;
}

$("platform").textContent = describe();
if (bleSupported()) {
  $("advice").textContent = (await bluetoothOn())
    ? "This browser can use Bluetooth."
    : "This browser can use Bluetooth, but Bluetooth looks switched off. Turn it on, then scan.";
  $("scan").addEventListener("click", onScan);
  $("scanner").hidden = false;
} else {
  $("advice").textContent = advice();
  $("bluefy").hidden = !(isSecureContext && isApple);
}
