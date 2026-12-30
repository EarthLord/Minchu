// Names the OS and browser, only to word the advice. Whether Bluetooth works is decided by
// bleSupported() in ble.js: browsers copy each other's names, so a name proves nothing.

export function detectPlatform({ userAgent: ua, maxTouchPoints = 0, brave } = navigator) {
  return { os: detectOs(ua, maxTouchPoints), browser: detectBrowser(ua, Boolean(brave)) };
}

function detectOs(ua, maxTouchPoints) {
  if (/iPhone|iPod/.test(ua)) return "iPhone";
  // iPads call themselves Macs, but no Mac has a touch screen.
  if (/iPad/.test(ua) || (/Macintosh/.test(ua) && maxTouchPoints > 1)) return "iPad";
  if (/Android/.test(ua)) return "Android";
  if (/CrOS/.test(ua)) return "ChromeOS";
  if (/Windows/.test(ua)) return "Windows";
  if (/Macintosh/.test(ua)) return "Mac";
  if (/Linux/.test(ua)) return "Linux";
  return null;
}

// Order matters: Edge, Opera and Samsung also say "Chrome", and nearly everything says "Safari".
function detectBrowser(ua, isBrave) {
  if (isBrave) return "Brave";
  if (/Edg(A|iOS)?\//.test(ua)) return "Edge";
  if (/OPR\/|OPT\//.test(ua)) return "Opera";
  if (/SamsungBrowser\//.test(ua)) return "Samsung Internet";
  if (/Firefox\/|FxiOS\//.test(ua)) return "Firefox";
  if (/CriOS\//.test(ua)) return "Chrome";
  // A page opened inside another app, such as a chat or QR scanner.
  if (/; wv\)/.test(ua) || (/iPhone|iPad/.test(ua) && !/Safari\//.test(ua))) return "an in-app browser";
  if (/Chrome\//.test(ua)) return "Chrome";
  if (/Safari\//.test(ua)) return "Safari";
  return null;
}
