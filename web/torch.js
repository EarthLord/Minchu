// Phone torch. The web has no torch control of its own: it's a setting of the rear camera, so it
// needs camera permission and stays lit only while the page keeps the camera open.
//
// onChange gets one of: "off", "on", "unsure", "interrupted".
// - unsure: the browser took the request but doesn't say whether the torch lit. Unsupported camera
//   settings can be skipped silently, and iOS 18 can report an old torch state (WebKit bug 280970).
// - interrupted: the phone paused the camera, e.g. when the page went to the background.
// A torch turned on outside this page can't be detected.

let stream = null;
let onChange = () => {};

export const torchPossible = () => Boolean(navigator.mediaDevices?.getUserMedia);

export const onTorchChange = (callback) => { onChange = callback; };

async function light(track) {
  await track.applyConstraints({ advanced: [{ torch: true }] });
  const lit = track.getSettings().torch === true || track.getCapabilities?.().torch === true;
  onChange(lit ? "on" : "unsure");
}

// Some phones offer the torch only once frames are flowing, so play the camera off-screen first.
// The time limit is for browsers that never start a video that isn't on the page.
async function startFrames() {
  const video = document.createElement("video");
  video.muted = true;
  video.playsInline = true;
  video.srcObject = stream;
  await Promise.race([
    video.play().catch(() => {}),
    new Promise((resolve) => setTimeout(resolve, 1000)),
  ]);
}

export async function torchOn() {
  stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" } });
  const track = stream.getVideoTracks()[0];
  try {
    await startFrames();
    await light(track);
  } catch (error) {
    torchOff();
    throw error;
  }
  track.addEventListener("mute", () => onChange("interrupted"));
  // The torch doesn't come back with the camera, so light it again.
  track.addEventListener("unmute", () => light(track).catch(torchOff));
  track.addEventListener("ended", torchOff);
}

export function torchOff() {
  stream?.getTracks().forEach((track) => track.stop());
  stream = null;
  onChange("off");
}
