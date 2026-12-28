#!/usr/bin/env python3
import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from collections.abc import Callable
from functools import partial
from pathlib import Path

MARKET = "my-claude-skills"
EXIT_UNEQUAL = 1
EXIT_ABSENT = 2
COMPILED = ".manifestos/interplay.md"
AGENT_COMPILED = ".manifestos/agents/*/interplay.md"
CHECKS = ("OK ", "WARN ", "FAIL ")
LOAD_FAULTS = ("FAIL ", "WARN stack ")
SESSION_FAULTS = (" is stale", " is missing")
STALE = re.compile(r"\S+ (?:stack subagents\.(.+?): )?.*? is stale \((?:changed: )?([^)]*)\)(?:; run (.+))?")
AGAIN = "fix that and run this command again"
Run = Callable[..., subprocess.CompletedProcess]


def read_json(path: Path) -> dict:
    """Return the object the file holds, empty when there is no file."""
    return json.loads(path.read_text()) if path.is_file() else {}


def advise(login: Path, command: str) -> str:
    """Return the claude plugin command to print, which acts on the login folder from any shell."""
    return f"`CLAUDE_CONFIG_DIR={shlex.quote(str(login))} claude plugin {command}`"


def find_clone(login: Path) -> Path | str:
    """Return the login folder's git clone of the marketplace, or what is missing and what to do about it."""
    if not login.is_dir():
        return f"no login folder at {login}; pass --login with Claude Code's config directory"
    known = read_json(login / "plugins/known_marketplaces.json").get(MARKET)
    if not known:
        add = advise(login, "marketplace add <its repository>")
        return f"{login} does not know the marketplace {MARKET}; add it with {add}"
    clone = Path(known["installLocation"])
    refresh = advise(login, f"marketplace update {MARKET}")
    return clone if (clone / ".git").exists() else f"no git clone at {clone}; run {refresh}"


def installed_entries(login: Path, clone: Path) -> list[tuple[str, dict, str | None]]:
    """Return each installed entry of the marketplace's plugins with its name and released version."""
    installed = read_json(login / "plugins/installed_plugins.json").get("plugins", {})
    suffix = f"@{MARKET}"
    ours = [(k.removesuffix(suffix), es) for k, es in sorted(installed.items()) if k.endswith(suffix)]
    return [(p, e, read_json(clone / p / ".claude-plugin/plugin.json").get("version")) for p, es in ours for e in es]


def attempt(run: Run, command: list[str], **options) -> subprocess.CompletedProcess:
    """Run the command and return how it ended, also when its program is not there."""
    try:
        return run(command, **options)
    except FileNotFoundError:
        return subprocess.CompletedProcess(command, 127, "", f"{command[0]} is not on PATH, install it")


def reason(done: subprocess.CompletedProcess) -> str:
    """Return what the finished command said about itself."""
    return done.stderr.strip() or (done.stdout or "").strip() or f"exit status {done.returncode}"


def failure(run: Run, command: list[str], **options) -> str:
    """Run the command and return what it said if it failed, else nothing."""
    done = attempt(run, command, **options)
    return reason(done) if done.returncode else ""


def claude(run: Run, *arguments: str) -> bool:
    """Run one claude plugin command, print why if it failed, and return whether it succeeded."""
    command = ["claude", "plugin", *arguments]
    if said := failure(run, command, stdout=subprocess.PIPE):
        print(f"failed: `{' '.join(command)}`: {said.splitlines()[-1]}; {AGAIN}")
    return not said


def update_plugins(login: Path, clone: Path, run: Run) -> tuple[int, int]:
    """Update each user-scope plugin behind the release and return how many were updated and how many failed."""
    updated = failed = 0
    for plugin, entry, new in installed_entries(login, clone):
        old, scope, name = entry["version"], entry["scope"], f"{plugin}@{MARKET}"
        if scope != "user":
            where = f" in {entry['projectPath']}" if "projectPath" in entry else ""
            todo = ""
            if new is None:
                uninstall = advise(login, f"uninstall --keep-data --scope {scope} {name}")
                todo = f", dropped from the release; run {uninstall} there"
            elif old != new:
                todo = f", release is {new}; run {advise(login, f'update {name} --scope {scope}')} there"
            print(f"left alone: {plugin} {old} at {scope} scope{where}{todo}")
        elif new is None:
            failed += 1
            print(f"failed: {plugin} is not in the release; run {advise(login, f'uninstall --keep-data {name}')}")
        elif old != new:
            if claude(run, "update", name, "--scope", "user"):
                updated += 1
                print(f"updated: {plugin} {old} to {new}")
            else:
                failed += 1
    return updated, failed


def differing_files(login: Path, clone: Path, run: Run) -> int:
    """Print a line for each installed user-scope file that is missing or unlike the clone's and return the count."""
    count = 0
    for plugin, entry, new in installed_entries(login, clone):
        if entry["scope"] != "user" or new is None:
            continue
        name = f"{plugin}@{MARKET}"
        redo = f"run {advise(login, f'uninstall --keep-data {name}')} then {advise(login, f'install {name}')}"
        listing = run(["git", "-C", str(clone / plugin), "ls-files", "-z"], stdout=subprocess.PIPE, check=True)
        for file in filter(None, listing.stdout.split("\0")):
            installed = Path(entry["installPath"]) / file
            if not installed.is_file() or installed.read_bytes() != (clone / plugin / file).read_bytes():
                count += 1
                print(f"{'differs' if installed.is_file() else 'missing'}: {installed}; {redo}")
    return count


def stale_stacks(project: Path, run: Run) -> bool:
    """Print a line for each stale stack of the project, or why it was not checked, and return whether any is stale."""
    done = attempt(run, ["uvx", "unharness@latest", "doctor"], cwd=project, stdout=subprocess.PIPE)
    checks = [line for line in (done.stdout or "").splitlines() if line.startswith(CHECKS)]
    if not checks:
        print(f"unchecked: {project}: {reason(done).splitlines()[-1]}; {AGAIN}")
    for line in checks:
        if line.startswith(LOAD_FAULTS) and not any(fault in line for fault in SESSION_FAULTS):
            print(f"unchecked: {project}: {line}")
    stacks: dict[tuple[str | None, str | None], dict[str, None]] = {}
    for key, changed, fix in (found.groups() for found in map(STALE.match, checks) if found):
        stacks.setdefault((key, fix), {}).update(dict.fromkeys(changed.split(", ")))
    for (key, fix), changed in stacks.items():
        who = f"{project}, agent {key}" if key else project
        print(f"stale: {who} ({', '.join(changed)}); run {fix or 'its compile command'} there")
    return bool(stacks)


def find_projects(folders: list[Path]) -> list[Path]:
    """Return the projects at or right under the folders, each once, and say what gave none."""
    if not folders:
        print("unchecked: no projects folder given; run this command again with the folder that holds your projects")
    projects = []
    for folder in (f.resolve() for f in folders):
        if not folder.is_dir():
            print(f"unchecked: {folder} is not a folder; give a folder that holds projects")
            continue
        near = (folder, *sorted(folder.iterdir()))
        here = [p.resolve() for p in near if (p / COMPILED).is_file() or any(p.glob(AGENT_COMPILED))]
        if not here:
            where = f"no {COMPILED} in {folder} or its direct children"
            print(f"unchecked: {where}; run this command again with the folder that directly holds your projects")
        projects += here
    return list(dict.fromkeys(projects))


def take_release(login: Path, folders: list[Path], run: Run) -> int:
    """Bring the login folder up to the marketplace's release and report what is left to do."""
    clone = find_clone(login)
    if isinstance(clone, str):
        print(f"error: {clone}", file=sys.stderr)
        return EXIT_ABSENT
    refreshed = claude(run, "marketplace", "update", MARKET)
    updated, failed = update_plugins(login, clone, run)
    differ = differing_files(login, clone, run)
    if updated:
        print("restart: running Claude Code sessions, to load what was updated")
    stale = sum(stale_stacks(project, run) for project in find_projects(folders))
    print(f"plugins updated: {updated}, files that differ: {differ}, projects stale: {stale}")
    return EXIT_UNEQUAL if differ or failed or not refreshed else 0


def main() -> int:
    """Read the command line and take the release."""
    default = os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude"
    parser = argparse.ArgumentParser(description="Take over a release of the plugin marketplace.")
    parser.add_argument("--login", type=Path, default=default, metavar="FOLDER", help="Claude Code config directory")
    parser.add_argument("folders", type=Path, nargs="*", metavar="PROJECTS_FOLDER", help="where projects are")
    args = parser.parse_args()
    login = args.login.resolve()
    env = {**os.environ, "CLAUDE_CONFIG_DIR": str(login)}
    run = partial(subprocess.run, env=env, stdin=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, errors="replace")
    return take_release(login, args.folders, run)


if __name__ == "__main__":
    sys.exit(main())
