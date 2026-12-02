# Thiqah downloads

The page clients download the Thiqah apps from: https://thiqahpos.github.io
English by default with an Arabic button. Windows comes first.

## Put a new version on the page

Publish a [release](https://github.com/thiqahpos/thiqahpos.github.io/releases/new) with one `.exe` or `.apk` and this tag:

    <app>-<device>-<version>-<build>      cashier-windows-1.3.2-7      waiter-android-1.1.2-5

Apps: `cashier`, `waiter`, `kds`, `cds`, `notifier`. Devices: `windows`, `android`.

The page shows the highest version and build of each app within a minute or two.

- For 24 hours after it is published, the app shows a "New" badge with how long ago. It goes away by itself.
- Hide a version: edit its release and tick **Set as a pre-release**. The page goes back to the one before it.
- Show it again: untick it.
- A wrong tag or a missing file: the "Update page from Releases" run in Actions fails and says what is wrong.

## iPhone and WhatsApp

Edited by hand in `apps.json`: `ios` (version and build) and `whatsapp`. The Windows and Android entries there are written by the workflow.

## Links to send

`/` Windows, `/#waiter` one app on Windows, `/#waiter-android`, `/#waiter-ios`, `/#android`, `/#ios`
