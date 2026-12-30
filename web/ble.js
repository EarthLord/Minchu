// All Web Bluetooth calls live here, so the page doesn't depend on the protocol
// (docs/ble-protocol.md; its characteristics aren't defined yet).

// Must match the UUID the firmware advertises.
export const MINCHU_SERVICE = "adc15082-0684-4935-969d-46147a5b2522";

export const bleSupported = () => "bluetooth" in navigator;

// False when Bluetooth is off or missing. Not every browser can tell, so assume it's on.
export async function bluetoothOn() {
  try {
    return (await navigator.bluetooth.getAvailability()) !== false;
  } catch {
    return true;
  }
}

// The list of nearby devices is the browser's own window: for privacy, a page only learns which
// device was picked. Must be called from a tap, or the browser refuses.
// Filters on the service, not the name: a name is easier to clash with, and the filter also gives
// the page access to that service after connecting.
export const scan = () =>
  navigator.bluetooth.requestDevice({ filters: [{ services: [MINCHU_SERVICE] }] });
