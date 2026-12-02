# Thiqah downloads page

Static page for GitHub Pages. Nothing to build.

- `index.html` – the page (English by default, Arabic button, Windows first).
- `apps.json` – version, build and link of every app on every device. **The only file to change for a new release.**

## apps.json

- `windows` / `android`: `version`, `build`, `url` (direct file link, so the download starts at once):
  `https://github.com/<owner>/<repo>/releases/download/<tag>/<file>`
- `ios`: `version`, `build`, `testflight` (public TestFlight link; empty = the WhatsApp button).
- A device set to `null` shows "not available".
- `whatsapp`: number with country code, digits only.
- `draft: true`: buttons without a link only show a message. Set to `false` before sending the page to clients.

## Links to send

`/` Windows · `/#waiter` one app on Windows · `/#waiter-android` · `/#waiter-ios` · `/#android` · `/#ios`

Apps: `cashier`, `waiter`, `kds`, `cds`, `notifier`.
