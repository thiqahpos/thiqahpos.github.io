"""Writes the Windows / Android entries of apps.json from this repo's Releases.

Release tag = <app>-<device>-<version>-<build>, e.g. cashier-windows-1.3.2-7.
For each app and device the highest version + build is shown. Releases marked
"Pre-release" and drafts are hidden. iPhone entries and the WhatsApp number in
apps.json are edited by hand and stay as they are.

  python3 update_apps.py releases.json apps.json
"""

import json
import re
import sys

APPS = ("cashier", "waiter", "kds", "cds", "notifier")
FILE_TYPE = {"windows": ".exe", "android": ".apk"}
TAG = re.compile(
    rf"({'|'.join(APPS)})-({'|'.join(FILE_TYPE)})-v?(\d+(?:\.\d+)+)[-+](\d+)", re.I
)


def newest(releases):
    """(app, device) -> entry, plus the problems worth telling about."""
    best, problems = {}, []
    for release in releases:
        if release["draft"] or release["prerelease"]:
            continue
        tag = release["tag_name"].strip()
        match = TAG.fullmatch(tag)
        if not match:
            problems.append(
                f'Release "{tag}" is not on the page: the tag must look like '
                "cashier-windows-1.3.2-7"
            )
            continue
        app, device = match[1].lower(), match[2].lower()
        file = next(
            (
                a
                for a in release["assets"]
                if a["name"].lower().endswith(FILE_TYPE[device])
                and a.get("state", "uploaded") == "uploaded"
            ),
            None,
        )
        if not file:
            problems.append(
                f'Release "{tag}" is not on the page: it has no {FILE_TYPE[device]} file'
            )
            continue
        order = (tuple(int(n) for n in match[3].split(".")), int(match[4]))
        if (app, device) in best and best[app, device][0] >= order:
            continue
        best[app, device] = (
            order,
            {
                "version": match[3],
                "build": int(match[4]),
                "url": file["browser_download_url"],
                "published": release["published_at"],
            },
        )
    return {key: entry for key, (_, entry) in best.items()}, problems


def apply(data, best):
    for app in APPS:
        for device in FILE_TYPE:
            data["apps"].setdefault(app, {})[device] = best.get((app, device))
    return data


def main(releases_path, apps_path):
    with open(releases_path, encoding="utf-8") as f:
        releases = json.load(f)
    with open(apps_path, encoding="utf-8") as f:
        data = json.load(f)
    best, problems = newest(releases)
    with open(apps_path, "w", encoding="utf-8") as f:
        json.dump(apply(data, best), f, indent=2, ensure_ascii=False)
        f.write("\n")
    for (app, device), entry in sorted(best.items()):
        print(f"{app} {device}: {entry['version']} ({entry['build']})")
    for problem in problems:
        print(f"::error::{problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
