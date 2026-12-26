#!/usr/bin/env python3
"""Merge the apps.json of each microfirmware's latest release into one.

  merge_apps.py <stable output> [<test output>]

Each URL in SOURCES is an apps.json that a release workflow publishes. The
stable output (the store's stable channel) holds every app of SOURCES, the
test output (its Testing channel) those and the apps of TEST_SOURCES, the
ones still being tested; each sorted by name. The stable output takes each
app's latest release; the test output its newest release, pre-releases
included, so a version published as a pre-release is tested before it
becomes the latest release and stable. A source that cannot be
fetched, two apps with one UUID or an app without the store's required
fields stops the script before any output is written, so a failed run
never replaces a good catalogue with a partial one.
"""

import json
import os
import sys
import urllib.request

SOURCES = [
    "https://github.com/volkerm25/sidecart_c64_emu/releases/latest/download/apps.json",
    "https://github.com/volkerm25/sidecart_800xl_emu/releases/latest/download/apps.json",
]

# Only in the Testing channel.
TEST_SOURCES = [
    "https://github.com/volkerm25/sidecart_cpc_emu/releases/latest/download/apps.json",
    "https://github.com/volkerm25/sidecart_apple2_emu/releases/latest/download/apps.json",
]

REQUIRED = ("uuid", "name", "description", "image", "tags", "devices",
            "binary", "md5", "version")


def fetch(url, api=False):
    headers = {"User-Agent": "merge-apps"}
    token = os.environ.get("GITHUB_TOKEN")
    if api and token:
        headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def newest(url):
    """The apps.json of the newest release, pre-releases included, of the
    repository whose releases/latest/download/apps.json url is."""
    parts = url.split("/")
    if parts[2] != "github.com" or parts[5:] != ["releases", "latest",
                                                 "download", "apps.json"]:
        return url
    releases = fetch("https://api.github.com/repos/%s/%s/releases?per_page=10"
                     % (parts[3], parts[4]), api=True)
    for release in releases:  # newest first
        if release.get("draft"):
            continue
        for asset in release.get("assets", []):
            if asset["name"] == "apps.json":
                return asset["browser_download_url"]
    return url


def collect(urls, apps, seen):
    for url in urls:
        for app in fetch(url).get("apps", []):
            missing = [k for k in REQUIRED if k not in app]
            if missing:
                sys.exit("%s: %s lacks %s" % (url, app.get("name"), missing))
            if app["uuid"] in seen:
                sys.exit("%s: UUID %s already in %s" % (url, app["uuid"],
                                                       seen[app["uuid"]]))
            seen[app["uuid"]] = url
            apps.append(app)


def write(path, apps):
    apps = sorted(apps, key=lambda a: a["name"].lower())
    with open(path, "w") as f:
        json.dump({"apps": apps}, f, indent=2)
        f.write("\n")
    for app in apps:
        print("%s: %s %s" % (path, app["name"], app["version"]))


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    stable = []
    collect(SOURCES, stable, {})
    if not stable:
        sys.exit("no apps")
    testing = []
    if len(sys.argv) == 3:
        collect([newest(url) for url in SOURCES + TEST_SOURCES], testing, {})
    write(sys.argv[1], stable)
    if len(sys.argv) == 3:
        write(sys.argv[2], testing)


if __name__ == "__main__":
    main()
