#!/usr/bin/env python3
"""Deny permission requests while the silence marker exists."""
import json
import os
import sys
from pathlib import Path
from typing import TextIO

HERE = Path(__file__).resolve().parent
MARKER_PATH_PARTS = (".claude", "work-silently")
SILENT_MODES = ("bypassPermissions", "auto")
SILENCE_TEMPLATE = HERE / "templates" / "permission-screens-silence.txt"


def read_permission_mode(stdin: TextIO) -> object:
    """Return the request's permission mode, or None where the input holds none."""
    try:
        data = json.load(stdin)
    except (ValueError, OSError):
        return None
    return data.get("permission_mode") if isinstance(data, dict) else None


def main(stdin: TextIO, stdout: TextIO, project_dir: Path, message: str) -> None:
    """Write a deny decision for a silent-mode request while the marker is a file."""
    if read_permission_mode(stdin) not in SILENT_MODES:
        return
    if not project_dir.joinpath(*MARKER_PATH_PARTS).is_file():
        return
    json.dump(
        {
            "hookSpecificOutput": {
                "hookEventName": "PermissionRequest",
                "decision": {"behavior": "deny", "message": message},
            }
        },
        stdout,
    )


if __name__ == "__main__":
    main(
        sys.stdin,
        sys.stdout,
        Path(os.environ.get("CLAUDE_PROJECT_DIR") or "."),
        SILENCE_TEMPLATE.read_text().strip(),
    )
    sys.exit(0)
