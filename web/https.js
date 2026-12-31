// Browsers only allow Bluetooth and the camera on HTTPS (or localhost), and a typed address can arrive over HTTP.
// Loaded as a classic script in <head> so it runs before anything else.
if (location.protocol === "http:" && !["localhost", "127.0.0.1"].includes(location.hostname)) {
  location.replace("https:" + location.href.slice("http:".length));
}
