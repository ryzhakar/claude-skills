import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

PLUGIN = Path(__file__).resolve().parents[1]
HOOKS = json.loads((PLUGIN / "hooks" / "hooks.json").read_text())["hooks"]
COMMANDS = [(event, hook["command"]) for event, groups in HOOKS.items() for group in groups for hook in group["hooks"]]


@pytest.mark.parametrize("event, command", COMMANDS)
def test_hook_command_runs_from_a_plugin_path_with_a_space(tmp_path, event, command):
    plugin = tmp_path / "with space" / PLUGIN.name
    shutil.copytree(PLUGIN, plugin)
    (tmp_path / ".claude").mkdir()
    (tmp_path / ".claude" / "work-silently").touch()
    env = dict(
        os.environ,
        CLAUDE_PLUGIN_ROOT=str(plugin),
        CLAUDE_PROJECT_DIR=str(tmp_path),
        CLAUDE_PLUGIN_DATA=str(tmp_path / "data"),
    )
    result = subprocess.run(
        command,
        shell=True,
        input=json.dumps({"hook_event_name": event}),
        capture_output=True,
        text=True,
        env=env,
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
