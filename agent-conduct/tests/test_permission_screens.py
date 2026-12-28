import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

PLUGIN = Path(__file__).resolve().parents[1]
HOOK = PLUGIN / "hooks" / "permission-screens.py"
MESSAGE = PLUGIN / "hooks" / "templates" / "permission-screens-silence.txt"


def run_hook(project_dir, stdin_text, env=None, cwd=None):
    """Run the hook script as Claude Code does, returning its stdout."""
    if env is None:
        env = dict(os.environ, CLAUDE_PROJECT_DIR=str(project_dir))
    result = subprocess.run(
        [sys.executable, str(HOOK)],
        input=stdin_text,
        capture_output=True,
        text=True,
        env=env,
        cwd=cwd,
    )
    assert result.returncode == 0
    return result.stdout


def payload(permission_mode="bypassPermissions", tool_name="Bash"):
    return json.dumps(
        {
            "session_id": "session-1",
            "hook_event_name": "PermissionRequest",
            "tool_name": tool_name,
            "tool_input": {"command": "echo ${(P)v}"},
            "permission_mode": permission_mode,
        }
    )


def mark_silent(project_dir):
    (project_dir / ".claude").mkdir(exist_ok=True)
    (project_dir / ".claude" / "work-silently").touch()


def test_marker_present_denies_the_request_with_the_message(tmp_path):
    mark_silent(tmp_path)
    assert json.loads(run_hook(tmp_path, payload())) == {
        "hookSpecificOutput": {
            "hookEventName": "PermissionRequest",
            "decision": {"behavior": "deny", "message": MESSAGE.read_text().strip()},
        }
    }


def test_marker_absent_leaves_the_screen(tmp_path):
    assert run_hook(tmp_path, payload()) == ""


def test_marker_directory_leaves_the_screen(tmp_path):
    (tmp_path / ".claude" / "work-silently").mkdir(parents=True)
    assert run_hook(tmp_path, payload()) == ""


def test_prompting_mode_leaves_the_screen(tmp_path):
    mark_silent(tmp_path)
    assert run_hook(tmp_path, payload("default")) == ""


def test_auto_mode_denies_the_request(tmp_path):
    mark_silent(tmp_path)
    output = json.loads(run_hook(tmp_path, payload("auto")))
    assert output["hookSpecificOutput"]["decision"]["behavior"] == "deny"


@pytest.mark.parametrize("stdin_text", ["", "{not json", "[]", "null", '"auto"', "7"])
def test_input_that_is_no_json_object_leaves_the_screen(tmp_path, stdin_text):
    mark_silent(tmp_path)
    assert run_hook(tmp_path, stdin_text) == ""


def test_unset_project_dir_falls_back_to_working_directory(tmp_path):
    mark_silent(tmp_path)
    env = {key: value for key, value in os.environ.items() if key != "CLAUDE_PROJECT_DIR"}
    output = json.loads(run_hook(tmp_path, payload(), env=env, cwd=tmp_path))
    assert output["hookSpecificOutput"]["decision"]["behavior"] == "deny"


def test_missing_mode_leaves_the_screen(tmp_path):
    mark_silent(tmp_path)
    request = json.loads(payload())
    del request["permission_mode"]
    assert run_hook(tmp_path, json.dumps(request)) == ""


@pytest.mark.parametrize("tool_name", ["Bash", "Edit", "WebFetch", "mcp__server__tool"])
def test_request_for_any_tool_is_denied_and_never_allowed(tmp_path, tool_name):
    mark_silent(tmp_path)
    output = run_hook(tmp_path, payload(tool_name=tool_name))
    assert json.loads(output)["hookSpecificOutput"]["decision"]["behavior"] == "deny"
    assert "allow" not in output
