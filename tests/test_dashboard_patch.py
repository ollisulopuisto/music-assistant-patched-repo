"""Offline regression checks for the patched upstream tree, without server services."""

import ast
import os
import sys
from pathlib import Path

import pytest


@pytest.fixture
def patched_server():
    root = os.environ.get('PATCHED_SERVER')
    if not root:
        pytest.skip('Set PATCHED_SERVER to an upstream tree with all server patches applied')
    return Path(root)


def test_dashboard_preserves_upstream_cast_types_and_idle_wiring(patched_server):
    source = (patched_server / 'music_assistant/providers/chromecast/dashboard.py').read_text()
    tree = ast.parse(source)
    imported = {name.name for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
                and node.module == 'pychromecast.const' for name in node.names}
    assert {'CAST_TYPE_CHROMECAST', 'CAST_TYPES'} <= imported
    assert 'watched_player_id' in source  # later patch0017 must also have applied
    assert 'IdleDashboardCloser' in source


def test_idle_timer_regressions(patched_server, tmp_path):
    # Run the real patched timer suite without upstream's service-heavy conftest.
    # The timer itself has only stdlib dependencies. No mocks replace its logic.
    import subprocess

    module = patched_server / 'music_assistant/providers/chromecast/idle_close.py'
    tests = patched_server / 'tests/providers/chromecast/test_idle_dashboard_close.py'
    isolated = tmp_path / 'test_idle.py'
    bootstrap = ('import importlib.util\n'
                 f'_spec=importlib.util.spec_from_file_location("idle_close", {str(module.resolve())!r})\n'
                 '_module=importlib.util.module_from_spec(_spec)\n'
                 '_spec.loader.exec_module(_module)\n'
                 'IdleDashboardCloser=_module.IdleDashboardCloser')
    isolated.write_text(tests.read_text().replace(
        'from music_assistant.providers.chromecast.idle_close import IdleDashboardCloser', bootstrap))
    subprocess.run([sys.executable, '-m', 'pytest', '-q', '-c', '/dev/null',
                    '--noconftest', str(isolated)], check=True)
