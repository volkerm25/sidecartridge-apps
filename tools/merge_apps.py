#!/usr/bin/env python3
"""Merge the apps.json of each microfirmware's latest release into one.

  merge_apps.py <output>

Each URL in SOURCES is an apps.json that a release workflow publishes. The
output holds every app of them, sorted by name. A source that cannot be
fetched, two apps with one UUID or an app without the store's required
fields stops the script before the output is written, so a failed run
never replaces a good catalogue with a partial one.
"""

import json
import sys
import urllib.request

SOURCES = [
    "https://github.com/volkerm25/sidecart_c64_emu/releases/latest/download/apps.json",
    "https://github.com/volkerm25/sidecart_800xl_emu/releases/latest/download/apps.json",
]

REQUIRED = ("uuid", "name", "description", "image", "tags", "devices",
            "binary", "md5", "version")


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "merge-apps"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    apps = []
    seen = {}
    for url in SOURCES:
        for app in fetch(url).get("apps", []):
            missing = [k for k in REQUIRED if k not in app]
            if missing:
                sys.exit("%s: %s lacks %s" % (url, app.get("name"), missing))
            if app["uuid"] in seen:
                sys.exit("%s: UUID %s already in %s" % (url, app["uuid"],
                                                       seen[app["uuid"]]))
            seen[app["uuid"]] = url
            apps.append(app)
    if not apps:
        sys.exit("no apps")
    apps.sort(key=lambda a: a["name"].lower())
    with open(sys.argv[1], "w") as f:
        json.dump({"apps": apps}, f, indent=2)
        f.write("\n")
    for app in apps:
        print("%s %s" % (app["name"], app["version"]))


if __name__ == "__main__":
    main()
