#!/usr/bin/env python3
"""
Print which upstream release the patches are for, as GitHub Actions step outputs.

The publish build and the pull request check both ask here, so a pull request is
tested against the same server and frontend that the build after its merge uses.
With versions of its own in the check, a new upstream release twice let a pull
request pass whose build then failed.

Usage:
    upstream.py                         the newest stable server release
    upstream.py --server-ref 2.11.2     that release instead, a beta too

`build` is the number for the next publish of that release: one past the highest in
the add-on's changelog, so a rebuild of an older release never reuses a version.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import subprocess
import time
import urllib.error
import urllib.request
from collections.abc import Iterable, Sequence

if __package__:
    from .changelog import SERVER_REPO, is_valid_ref
else:
    from changelog import SERVER_REPO, is_valid_ref

_RELEASE_RE = re.compile(r"\d+\.\d+\.\d+")
_ATTEMPTS = 4
_ANY_RELEASE_RE = re.compile(rf"{_RELEASE_RE.pattern}(?:(?:b|rc|\.dev)\d+)?")
_ADDON_CHANGELOG = (
    pathlib.Path(__file__).parent.parent / "music-assistant-upnext-test" / "CHANGELOG.md"
)
# upstream moved from a version to the URL of a wheel; accept both
_FRONTEND_RE = re.compile(
    r"^music-assistant-frontend(?:==(\S+)|\s*@\s*\S*/releases/download/([^/\s]+)/\S*)", re.MULTILINE
)


def newest_release(tags: Iterable[str]) -> str:
    """Return the highest x.y.z tag."""
    releases = [tag for tag in tags if _RELEASE_RE.fullmatch(tag)]
    if not releases:
        raise SystemExit("no upstream release tag found")
    return max(releases, key=lambda tag: tuple(map(int, tag.split("."))))


def frontend_pin(requirements: str) -> str:
    """Return the frontend version that the server's requirements_all.txt pins."""
    match = _FRONTEND_RE.search(requirements)
    pin = (match[1] or match[2]) if match else ""
    if not is_valid_ref(pin):
        raise SystemExit("no usable music-assistant-frontend pin in the server's requirements")
    return pin


def next_build(server_ref: str, changelog: str) -> int:
    """Return the number of the next `<server_ref>-upnext.N` after those in the changelog."""
    published = re.findall(rf"^## {re.escape(server_ref)}-upnext\.(\d+)$", changelog, re.MULTILINE)
    return max(map(int, published), default=0) + 1


def list_tags() -> list[str]:
    """Return the tags of the upstream server repository."""
    result = subprocess.run(
        ["git", "ls-remote", "--tags", "--refs", f"https://github.com/{SERVER_REPO}"],
        check=True,
        capture_output=True,
        text=True,
        timeout=60,
    )
    return [line.rpartition("refs/tags/")[2] for line in result.stdout.splitlines()]


def read_requirements(server_ref: str) -> str:
    """Return the requirements_all.txt of a server tag."""
    url = f"https://raw.githubusercontent.com/{SERVER_REPO}/{server_ref}/requirements_all.txt"
    attempt = 1
    while True:
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                return response.read().decode()
        except urllib.error.URLError as err:
            # an overloaded GitHub answers a moment later; a missing file never does
            if attempt == _ATTEMPTS or getattr(err, "code", 500) < 500:
                raise
            time.sleep(5 * attempt)
            attempt += 1


def main(argv: Sequence[str] | None = None) -> None:
    """Print the server and frontend versions to build."""
    parser = argparse.ArgumentParser(description="Print the upstream versions to build")
    parser.add_argument("--server-ref", default="", help="default: the newest stable release")
    args = parser.parse_args(argv)
    server_ref = args.server_ref or newest_release(list_tags())
    if not _ANY_RELEASE_RE.fullmatch(server_ref):
        raise SystemExit(f"not a release tag of the server: {server_ref!r}")
    frontend_ref = frontend_pin(read_requirements(server_ref))
    print(f"server_ref={server_ref}")
    print(f"frontend_ref={frontend_ref}")
    print(f"build={next_build(server_ref, _ADDON_CHANGELOG.read_text(encoding='utf-8'))}")


if __name__ == "__main__":
    main()
