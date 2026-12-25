import io
import urllib.error

import pytest

from scripts import upstream
from scripts.upstream import frontend_pin, main, newest_release, next_build


def test_newest_release_sorts_by_number_and_skips_prereleases():
    tags = ["2.9.12", "2.10.8", "2.11.2", "2.11.10", "2.12.0b1", "2.12.0rc2", "v9.9.9", "3.0"]
    assert newest_release(tags) == "2.11.10"


def test_newest_release_without_a_release():
    with pytest.raises(SystemExit, match="no upstream release"):
        newest_release(["2.12.0b1"])


@pytest.mark.parametrize(
    "line",
    [
        "music-assistant-frontend==2.17.405.post2",
        "music-assistant-frontend @ https://github.com/music-assistant/frontend/releases/download/"
        "2.17.405.post2/music_assistant_frontend-2.17.405.post2-py3-none-any.whl#sha256=0123",
    ],
)
def test_frontend_pin_reads_both_spellings(line):
    requirements = f"music-assistant-models==1.2.3\r\n{line}\r\nmutagen==1.47.0\r\n"
    assert frontend_pin(requirements) == "2.17.405.post2"


@pytest.mark.parametrize("requirements", ["", "music-assistant-frontend==$(id)\n"])
def test_frontend_pin_refuses_what_it_cannot_read(requirements):
    with pytest.raises(SystemExit, match="no usable music-assistant-frontend pin"):
        frontend_pin(requirements)


@pytest.fixture(autouse=True)
def _no_published_builds(monkeypatch, tmp_path):
    changelog = tmp_path / "CHANGELOG.md"
    changelog.touch()
    monkeypatch.setattr(upstream, "_ADDON_CHANGELOG", changelog)


def test_main_prints_step_outputs(monkeypatch, capsys):
    asked = []

    def _read(ref):
        asked.append(ref)
        return "music-assistant-frontend==1.2.3\n"

    monkeypatch.setattr(upstream, "read_requirements", _read)
    monkeypatch.setattr(upstream, "list_tags", lambda: ["2.11.1", "2.11.2"])
    main([])
    assert capsys.readouterr().out == "server_ref=2.11.2\nfrontend_ref=1.2.3\nbuild=1\n"
    main(["--server-ref", "2.10.8"])
    assert capsys.readouterr().out == "server_ref=2.10.8\nfrontend_ref=1.2.3\nbuild=1\n"
    assert asked == ["2.11.2", "2.10.8"]


@pytest.mark.parametrize("tag", ["2.12.0b2", "2.12.0rc1", "2.12.0.dev2026122503"])
def test_main_builds_a_prerelease_on_request(monkeypatch, capsys, tag):
    monkeypatch.setattr(
        upstream, "read_requirements", lambda ref: "music-assistant-frontend==1.2.3\n"
    )
    main(["--server-ref", tag])
    assert capsys.readouterr().out == f"server_ref={tag}\nfrontend_ref=1.2.3\nbuild=1\n"


# the ref becomes part of the add-on's version, which a branch name cannot be
@pytest.mark.parametrize("ref", ["2.11.2\nfrontend_ref=evil", "dev", "../2.11.2", "2.11"])
def test_main_refuses_what_is_not_a_release_tag(monkeypatch, ref):
    monkeypatch.setattr(upstream, "read_requirements", lambda ref: pytest.fail("must not fetch"))
    with pytest.raises(SystemExit, match="not a release tag"):
        main(["--server-ref", ref])


def _http_error(code):
    return urllib.error.HTTPError("https://example.invalid", code, "", None, None)


def _urlopen(monkeypatch, *answers):
    """Answer each request in turn; return the waits in between."""
    waits, queue = [], list(answers)

    def _answer(url, timeout):
        answer = queue.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return io.BytesIO(answer)

    monkeypatch.setattr(upstream.urllib.request, "urlopen", _answer)
    monkeypatch.setattr(upstream.time, "sleep", waits.append)
    return waits


def test_requirements_are_asked_for_again_when_github_is_overloaded(monkeypatch):
    waits = _urlopen(monkeypatch, _http_error(503), urllib.error.URLError("reset"), b"a==1\n")
    assert upstream.read_requirements("2.11.2") == "a==1\n"
    assert waits == [5, 10]


@pytest.mark.parametrize(("code", "asked"), [(404, 1), (503, 4)])
def test_requirements_that_stay_away_are_an_error(monkeypatch, code, asked):
    waits = _urlopen(monkeypatch, *[_http_error(code)] * asked)
    with pytest.raises(urllib.error.HTTPError):
        upstream.read_requirements("2.11.2")
    assert len(waits) == asked - 1


def test_next_build_counts_on_from_the_highest_of_that_release():
    changelog = "## 2.11.2-upnext.2\n## 2.11.1-upnext.9\n## 2.11.1-upnext.10\n## 2.11.10-upnext.30\n"
    assert next_build("2.11.1", changelog) == 11
    assert next_build("2.11.2", changelog) == 3
    assert next_build("2.12.0", changelog) == 1
