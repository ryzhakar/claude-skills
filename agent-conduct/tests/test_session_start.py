import json
import os
import re
import subprocess
from pathlib import Path

import pytest

PLUGIN = Path(__file__).resolve().parents[1]
HOOK_NAME = "session-start.sh"
SESSION_START_GROUPS = json.loads((PLUGIN / "hooks" / "hooks.json").read_text())["hooks"]["SessionStart"]
MANDATE = (PLUGIN / "hooks" / "templates" / "silence-mandate.txt").read_text()
SKILL_BODY = (PLUGIN / "skills" / "work-silently" / "SKILL.md").read_text().split("---\n", 2)[2]
RESTORED = f"{MANDATE}\n{SKILL_BODY}"


def start_session(source, env, cwd):
    """Run the hook's command for a session of this source as Claude Code does, returning its stdout."""
    commands = [
        hook["command"]
        for group in SESSION_START_GROUPS
        if group.get("matcher") in (None, "", "*") or re.fullmatch(group["matcher"], source)
        for hook in group["hooks"]
        if HOOK_NAME in hook["command"]
    ]
    output = ""
    for command in commands:
        result = subprocess.run(
            command,
            shell=True,
            input=json.dumps({"hook_event_name": "SessionStart", "source": source}),
            capture_output=True,
            text=True,
            env=env,
            cwd=cwd,
        )
        assert result.returncode == 0, result.stderr
        output += result.stdout
    return output


@pytest.mark.parametrize(
    "source, marker, project_dir_set, expected",
    [
        pytest.param("startup", "file in project", True, RESTORED, id="startup"),
        pytest.param("resume", "file in project", True, RESTORED, id="resume"),
        pytest.param("compact", "file in project", True, RESTORED, id="compact"),
        pytest.param("fork", "file in project", True, RESTORED, id="fork"),
        pytest.param("startup", "file in project", False, RESTORED, id="project-dir-unset"),
        pytest.param("clear", "file in project", True, RESTORED, id="clear"),
        pytest.param("startup", None, True, "", id="no-marker"),
        pytest.param("startup", "directory in project", True, "", id="marker-is-directory"),
        pytest.param("startup", "file in working folder", True, "", id="marker-outside-project"),
    ],
)
def test_session_start_restores_silence_only_under_the_project_marker(
    tmp_path, source, marker, project_dir_set, expected
):
    project = tmp_path / "my project"
    working_folder = tmp_path / "elsewhere" if project_dir_set else project
    project.mkdir()
    working_folder.mkdir(exist_ok=True)
    if marker:
        marked = working_folder if marker == "file in working folder" else project
        path = marked / ".claude" / "work-silently"
        path.parent.mkdir()
        if marker == "directory in project":
            path.mkdir()
        else:
            path.touch()
    env = {key: value for key, value in os.environ.items() if key != "CLAUDE_PROJECT_DIR"}
    env["CLAUDE_PLUGIN_ROOT"] = str(PLUGIN)
    if project_dir_set:
        env["CLAUDE_PROJECT_DIR"] = str(project)
    assert start_session(source, env, working_folder) == expected
