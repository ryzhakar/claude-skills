import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

NONE_GIVEN = "unchecked: no projects folder given; run this command again with the folder that holds your projects"
COMMAND = Path(__file__).resolve().parents[1] / "take_release.py"
MARKET = "my-claude-skills"

FAKE_CLAUDE = """
import json, os, shutil, sys
from pathlib import Path
login = Path(os.environ["CLAUDE_CONFIG_DIR"])
with open(os.environ["CALLS"], "a") as calls:
    calls.write(f"claude {' '.join(sys.argv[1:])} @ {login}\\n")
if " ".join(sys.argv[1:4]) == os.environ.get("FAIL", ""):
    sys.exit("fake: no network")
if sys.argv[1:4] == ["plugin", "marketplace", "update"]:
    for plugin, version in json.loads(os.environ.get("NEXT_RELEASE", "{}")).items():
        manifest = Path(os.environ["CLONE"]) / plugin / ".claude-plugin/plugin.json"
        manifest.write_text(json.dumps({"version": version}))
if sys.argv[1:3] == ["plugin", "update"]:
    plugin = sys.argv[3].split("@")[0]
    clone = Path(os.environ["CLONE"]) / plugin
    version = json.loads((clone / ".claude-plugin/plugin.json").read_text())["version"]
    target = login / "plugins/cache" / plugin / version
    shutil.copytree(clone, target, dirs_exist_ok=True)
    record = login / "plugins/installed_plugins.json"
    installed = json.loads(record.read_text())
    for entry in installed["plugins"][sys.argv[3]]:
        if entry["scope"] == "user":
            entry.update(version=version, installPath=str(target))
    record.write_text(json.dumps(installed))
"""

FAKE_UVX = """
import os, sys
from pathlib import Path
with open(os.environ["CALLS"], "a") as calls:
    calls.write(f"uvx {' '.join(sys.argv[1:])} in {Path.cwd().name} @ {os.environ['CLAUDE_CONFIG_DIR']}\\n")
fault = Path(".manifestos/fault")
if fault.exists():
    sys.exit(fault.read_text())
report = Path(".manifestos/doctor")
lines = report.read_text() if report.exists() else "OK config: found\\n"
print(lines, end="")
sys.exit(any(line.startswith("FAIL ") for line in lines.splitlines()))
"""


class Machine:
    def __init__(self, root: Path):
        self.root = root
        self.login = root / "login"
        self.clone = root / "clone"
        self.projects = root / "projects"
        self.calls = root / "calls"
        self.installed: dict[str, list[dict]] = {}
        self.env = {
            "PATH": f"{root / 'bin'}{os.pathsep}{os.environ['PATH']}",
            "HOME": str(root),
            "CALLS": str(self.calls),
            "CLONE": str(self.clone),
            "GIT_CONFIG_GLOBAL": os.devnull,
        }
        for name, body in (("claude", FAKE_CLAUDE), ("uvx", FAKE_UVX)):
            fake = self.write(root / "bin" / name, f"#!{sys.executable}\n{body}")
            fake.chmod(0o755)
        self.projects.mkdir()
        self.clone.mkdir()
        self.git("init", "-q")
        self.write_json(self.login / "plugins/known_marketplaces.json", {MARKET: {"installLocation": str(self.clone)}})
        self.save_installed()

    def write(self, path: Path, text: str) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def write_json(self, path: Path, data: dict) -> None:
        self.write(path, json.dumps(data))

    def git(self, *args: str) -> None:
        subprocess.run(["git", "-C", str(self.clone), *args], check=True, env=self.env)

    def save_installed(self) -> None:
        self.write_json(self.login / "plugins/installed_plugins.json", {"version": 2, "plugins": self.installed})

    def release(self, plugin: str, version: str) -> None:
        self.write_json(self.clone / plugin / ".claude-plugin/plugin.json", {"version": version})
        self.write(self.clone / plugin / "skills/a/SKILL.md", f"text of {version}\n")
        self.git("add", "-A")

    def install(self, plugin: str, version: str, scope: str = "user", **extra: str) -> Path:
        path = self.login / "plugins/cache" / plugin / version
        self.write_json(path / ".claude-plugin/plugin.json", {"version": version})
        self.write(path / "skills/a/SKILL.md", f"text of {version}\n")
        entry = {"scope": scope, "version": version, "installPath": str(path), **extra}
        self.installed.setdefault(f"{plugin}@{MARKET}", []).append(entry)
        self.save_installed()
        return path

    def project(self, path: str, *doctor: str, fault: str | None = None) -> None:
        self.write(self.projects / path / ".manifestos/interplay.md", "start text\n")
        if doctor:
            self.write(self.projects / path / ".manifestos/doctor", "".join(f"{line}\n" for line in doctor))
        if fault:
            self.write(self.projects / path / ".manifestos/fault", fault)

    def run(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [str(COMMAND), "--login", str(self.login), *args], capture_output=True, text=True, env=self.env
        )

    def called(self) -> list[str]:
        return self.calls.read_text().splitlines() if self.calls.exists() else []


def advised(machine: Machine, command: str) -> str:
    return f"`CLAUDE_CONFIG_DIR={machine.login} claude plugin {command}`"


@pytest.fixture
def machine(tmp_path: Path) -> Machine:
    return Machine(tmp_path)


def test_a_missing_login_folder_is_refused_with_advice(machine):
    result = machine.run("--login", str(machine.root / "absent"))
    assert result.returncode == 2
    assert "pass --login" in result.stderr
    assert machine.called() == []


def test_a_missing_marketplace_is_refused_with_advice(machine):
    (machine.login / "plugins/known_marketplaces.json").rename(machine.root / "moved")
    result = machine.run()
    assert result.returncode == 2
    assert f"CLAUDE_CONFIG_DIR={machine.login} claude plugin marketplace add" in result.stderr
    assert machine.called() == []


@pytest.mark.parametrize("lost", ["", ".git"])
def test_a_broken_or_missing_clone_gets_advice_that_keeps_the_plugins(machine, lost):
    (machine.clone / lost).rename(machine.root / "moved")
    result = machine.run()
    assert result.returncode == 2
    assert result.stderr.splitlines() == [
        f"error: no git clone at {machine.clone}; run {advised(machine, f'marketplace update {MARKET}')}"
    ]
    assert machine.called() == []


def test_a_plugin_behind_the_release_is_updated_in_that_login(machine):
    machine.release("alpha", "1.1.0")
    machine.release("beta", "2.0.0")
    machine.install("alpha", "1.0.0")
    machine.install("beta", "2.0.0")
    result = machine.run()
    assert result.returncode == 0, result.stdout + result.stderr
    assert machine.called() == [
        f"claude plugin marketplace update {MARKET} @ {machine.login}",
        f"claude plugin update alpha@{MARKET} --scope user @ {machine.login}",
    ]
    assert result.stdout.splitlines() == [
        "updated: alpha 1.0.0 to 1.1.0",
        "restart: running Claude Code sessions, to load what was updated",
        NONE_GIVEN,
        "plugins updated: 1, files that differ: 0, projects stale: 0",
    ]


def test_an_install_of_another_scope_is_named_and_left_alone(machine):
    machine.release("alpha", "1.1.0")
    machine.install("alpha", "1.0.0", scope="project", projectPath="/work/one")
    result = machine.run()
    assert result.returncode == 0, result.stdout + result.stderr
    assert machine.called() == [f"claude plugin marketplace update {MARKET} @ {machine.login}"]
    assert (
        f"left alone: alpha 1.0.0 at project scope in /work/one, release is 1.1.0; "
        f"run {advised(machine, f'update alpha@{MARKET} --scope project')} there" in result.stdout.splitlines()
    )


def test_a_file_that_differs_from_the_release_or_is_missing_fails_the_run(machine):
    machine.release("alpha", "1.0.0")
    machine.write(machine.clone / "alpha/untracked", "not part of the release\n")
    path = machine.install("alpha", "1.0.0")
    (path / "skills/a/SKILL.md").write_text("an older text\n")
    (path / ".claude-plugin/plugin.json").rename(machine.root / "moved")
    result = machine.run()
    assert result.returncode == 1
    uninstall = advised(machine, f"uninstall --keep-data alpha@{MARKET}")
    install = advised(machine, f"install alpha@{MARKET}")
    reinstall = f"run {uninstall} then {install}"
    assert result.stdout.splitlines() == [
        f"missing: {path}/.claude-plugin/plugin.json; {reinstall}",
        f"differs: {path}/skills/a/SKILL.md; {reinstall}",
        NONE_GIVEN,
        "plugins updated: 0, files that differ: 2, projects stale: 0",
    ]


@pytest.mark.parametrize("failing", [f"plugin marketplace update", f"plugin update alpha@{MARKET}"])
def test_a_failed_update_fails_the_run_and_says_what_to_do(machine, failing):
    machine.release("alpha", "1.1.0")
    machine.install("alpha", "1.0.0")
    machine.env["FAIL"] = failing
    result = machine.run()
    assert result.returncode == 1
    failure = next(line for line in result.stdout.splitlines() if line.startswith("failed: "))
    assert "fake: no network" in failure
    assert "run this command again" in failure


def test_a_plugin_that_the_release_dropped_is_named_and_fails_the_run(machine):
    machine.install("gone", "1.0.0")
    result = machine.run()
    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stdout.splitlines()[0] == (
        f"failed: gone is not in the release; run {advised(machine, f'uninstall --keep-data gone@{MARKET}')}"
    )
    assert machine.called() == [f"claude plugin marketplace update {MARKET} @ {machine.login}"]


def stale_line(status: str, name: str, file: str, changed: str, command: str) -> str:
    return f"{status} {name}: .manifestos/{file} is stale ({changed}); run {command}"


def main_line(changed: str, file: str = "interplay.md") -> str:
    return stale_line("FAIL", f".manifestos/{file}", file, changed, "/compile-commitments")


def key_line(key: str, changed: str) -> str:
    name, file = f"stack subagents.{key}", f"agents/{key}/interplay.md"
    return stale_line("WARN", name, file, changed, f"/compile-commitments {key}")


def test_stale_projects_are_named_with_what_changed_and_do_not_fail_the_run(machine):
    machine.project(".", main_line("changed: tdd, kiss"))
    machine.project("fresh")
    machine.project("old", main_line("reordered"))
    machine.project("deep/down", main_line("changed: tdd"))
    (machine.projects / "plain").mkdir()
    result = machine.run(str(machine.projects))
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        f"stale: {machine.projects} (tdd, kiss); run /compile-commitments there",
        f"stale: {machine.projects}/old (reordered); run /compile-commitments there",
        "plugins updated: 0, files that differ: 0, projects stale: 2",
    ]
    asked = [line for line in machine.called() if line.startswith("uvx")]
    assert asked == [
        f"uvx unharness@latest doctor in {name} @ {machine.login}" for name in ("projects", "fresh", "old")
    ]


def test_each_stale_stack_is_named_once_and_its_project_counted_once(machine):
    missing = "WARN stack subagents.new: .manifestos/agents/new/interplay.md is missing; run /compile-commitments new"
    machine.project(
        "one",
        main_line("changed: kiss"),
        main_line("changed: kiss, tdd", "commitments.md"),
        "OK config: found",
        key_line("reviewer", "changed: tdd"),
        missing,
    )
    machine.project("two", "OK config: found", key_line("dev:writer", "changed: two"))
    result = machine.run(str(machine.projects))
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        f"stale: {machine.projects}/one (kiss, tdd); run /compile-commitments there",
        f"stale: {machine.projects}/one, agent reviewer (tdd); run /compile-commitments reviewer there",
        f"stale: {machine.projects}/two, agent dev:writer (two); run /compile-commitments dev:writer there",
        "plugins updated: 0, files that differ: 0, projects stale: 2",
    ]


def test_a_project_that_could_not_be_checked_is_named_with_the_reason(machine):
    machine.project("broken", fault="unharness: config is missing\n")
    result = machine.run(str(machine.projects), str(machine.root / "absent"))
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines()[:2] == [
        f"unchecked: {machine.root}/absent is not a folder; give a folder that holds projects",
        f"unchecked: {machine.projects}/broken: unharness: config is missing; "
        "fix that and run this command again",
    ]


def test_a_machine_without_uvx_is_told_to_install_it(machine):
    machine.project("one")
    (machine.root / "bin/uvx").rename(machine.root / "moved")
    (machine.root / "bin/git").symlink_to(shutil.which("git"))
    (machine.root / "bin/python3").symlink_to(sys.executable)
    machine.env["PATH"] = str(machine.root / "bin")
    result = machine.run(str(machine.projects))
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines()[0] == (
        f"unchecked: {machine.projects}/one: uvx is not on PATH, install it; fix that and run this command again"
    )


@pytest.mark.parametrize("variable", [True, False])
def test_the_login_folder_defaults_to_the_one_claude_code_uses(machine, variable):
    if variable:
        machine.env["CLAUDE_CONFIG_DIR"] = str(machine.login)
    else:
        machine.login = machine.login.rename(machine.root / ".claude")
    result = subprocess.run([str(COMMAND)], capture_output=True, text=True, env=machine.env)
    assert result.returncode == 0, result.stdout + result.stderr
    assert machine.called() == [f"claude plugin marketplace update {MARKET} @ {machine.login}"]


@pytest.mark.parametrize("given", [[], ["projects"]])
def test_a_run_that_looked_at_no_project_says_so(machine, given):
    machine.project("group/deep")
    result = machine.run(*(str(machine.root / name) for name in given))
    assert result.returncode == 0, result.stdout + result.stderr
    found = (
        f"unchecked: no .manifestos/interplay.md in {machine.projects} or its direct children; "
        "run this command again with the folder that directly holds your projects"
    )
    assert result.stdout.splitlines() == [
        found if given else NONE_GIVEN,
        "plugins updated: 0, files that differ: 0, projects stale: 0",
    ]


def test_advice_followed_from_any_shell_acts_on_the_login_that_was_taken_over(machine):
    machine.login = machine.login.rename(machine.root / "a login")
    machine.release("alpha", "1.0.0")
    machine.release("beta", "2.0.0")
    (machine.install("alpha", "1.0.0") / "skills/a/SKILL.md").write_text("an older text\n")
    machine.install("beta", "1.0.0", scope="project", projectPath="/work/one")
    machine.install("gone", "1.0.0")
    advised = re.findall(r"`([^`]*)`", machine.run().stdout)
    machine.calls.unlink()
    elsewhere = {**machine.env, "CLAUDE_CONFIG_DIR": str(machine.root / "another")}
    for command in advised:
        subprocess.run(command, shell=True, check=True, env=elsewhere)
    assert len(advised) == 4
    assert [line.split(" @ ")[1] for line in machine.called()] == [str(machine.login)] * 4


def test_a_dropped_plugin_at_another_scope_gets_advice_to_uninstall_it_there(machine):
    machine.install("gone", "1.0.0", scope="project", projectPath="/work/one")
    result = machine.run()
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines()[0] == (
        "left alone: gone 1.0.0 at project scope in /work/one, dropped from the release; "
        f"run {advised(machine, f'uninstall --keep-data --scope project gone@{MARKET}')} there"
    )


def test_a_plugin_of_another_marketplace_is_left_out(machine):
    machine.installed["other@elsewhere"] = [{"scope": "user", "version": "1.0.0", "installPath": "/nowhere"}]
    machine.save_installed()
    result = machine.run()
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == [NONE_GIVEN, "plugins updated: 0, files that differ: 0, projects stale: 0"]


def test_a_project_reached_through_two_folders_is_checked_and_counted_once(machine):
    machine.project("one", main_line("changed: tdd"))
    result = machine.run(str(machine.projects), str(machine.projects / "one"))
    assert result.stdout.splitlines() == [
        f"stale: {machine.projects}/one (tdd); run /compile-commitments there",
        "plugins updated: 0, files that differ: 0, projects stale: 1",
    ]
    assert len([line for line in machine.called() if line.startswith("uvx")]) == 1


def test_the_release_that_the_refresh_brought_is_the_one_taken(machine):
    machine.release("alpha", "1.0.0")
    machine.install("alpha", "1.0.0")
    machine.env["NEXT_RELEASE"] = json.dumps({"alpha": "1.1.0"})
    result = machine.run()
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines()[0] == "updated: alpha 1.0.0 to 1.1.0"


def test_a_stack_that_cannot_load_is_named_with_the_line_of_doctor(machine):
    tried = "did not resolve; tried /login/plugins/cache/market/tools/1.0.0/skills"
    failed = [
        f"FAIL element dropped: element dropped {tried}/dropped/SKILL.md",
        f"FAIL stack you: element dropped {tried}/dropped/SKILL.md",
        f"WARN stack subagents.reviewer: element renamed {tried}/renamed/SKILL.md",
    ]
    missing = "FAIL .manifestos/commitments.md: .manifestos/commitments.md is missing; run /compile-commitments"
    other = "WARN prompt size: shortest mode cannot compile: no digest"
    machine.project("one", "OK config: found", *failed, missing, other, key_line("writer", "changed: tdd"))
    result = machine.run(str(machine.projects))
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        *(f"unchecked: {machine.projects}/one: {line}" for line in failed),
        f"stale: {machine.projects}/one, agent writer (tdd); run /compile-commitments writer there",
        "plugins updated: 0, files that differ: 0, projects stale: 1",
    ]


def test_a_project_with_only_agent_stacks_is_checked(machine):
    own = machine.projects / "solo/.manifestos"
    machine.write(own / "agents/writer/interplay.md", "start text\n")
    machine.write(own / "doctor", f"{key_line('writer', 'changed: tdd')}\n")
    result = machine.run(str(machine.projects))
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        f"stale: {machine.projects}/solo, agent writer (tdd); run /compile-commitments writer there",
        "plugins updated: 0, files that differ: 0, projects stale: 1",
    ]
