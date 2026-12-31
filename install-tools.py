#!/usr/bin/env python3
"""Install or undo the four user commands with conflict checks."""
import fcntl
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


HOME = Path.home()
SCRIPTS = HOME / ".config/scripts"
SOURCE = Path(__file__).resolve().parent / "scripts"
STATE = Path(os.environ.get("XDG_STATE_HOME") or HOME / ".local/state") / "kaamos/maintenance-1.5.1"
TOOLS = ("snapshot", "update", "cleanup", "health")
ALIASES = (
    "alias up='~/.config/scripts/update' update='~/.config/scripts/update'",
    "alias cleanup='~/.config/scripts/cleanup' snapshot='~/.config/scripts/snapshot' health='~/.config/scripts/health'",
)


@dataclass(frozen=True)
class File:
    data: bytes
    mode: int


@dataclass(frozen=True)
class Change:
    name: str
    target: Path
    before: Optional[File]
    after: Optional[File]


def destination(name):
    if name == "zshrc":
        return (HOME / ".zshrc").resolve(strict=True)
    return SCRIPTS.resolve() / name


def read_file(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(info.st_mode):
        sys.exit(f"Check nonregular target {path}")
    return File(path.read_bytes(), info.st_mode & 0o777)


def upgrade_aliases(data):
    """Recognize the original one-line setup and both versions of the alias pair."""
    lines = data.decode().splitlines(keepends=True)
    first, second = ({line, line.replace("'", "")} for line in ALIASES)
    starts = [i for i, line in enumerate(lines) if line.strip() in first]
    extras = [i for i, line in enumerate(lines) if line.strip() in second]
    if len(starts) != 1 or (extras and extras != [starts[0] + 1]):
        sys.exit("Unexpected Void alias block in ~/.zshrc")
    start = starts[0]
    end = start + 1 + len(extras)
    indent = lines[start][:len(lines[start]) - len(lines[start].lstrip())]
    newline = "\r\n" if lines[start].endswith("\r\n") else "\n"
    lines[start:end] = [indent + alias + newline for alias in ALIASES]
    return "".join(lines).encode()


def plan_install():
    changes = []
    targets = set()
    for name in (*TOOLS, "zshrc"):
        path = destination(name)
        if path in targets:
            sys.exit(f"Duplicate install target {path}")
        targets.add(path)
        old = read_file(path)
        if name == "zshrc":
            new = File(upgrade_aliases(old.data), old.mode)
        else:
            mode = (old.mode | stat.S_IXUSR) if old else 0o755
            new = File((SOURCE / name).read_bytes(), mode)
        if new == old:
            continue
        if name == "snapshot":
            compile(new.data, name, "exec")
        else:
            shell = "zsh" if name == "zshrc" else "bash"
            subprocess.run([shell, "-n"], input=new.data, check=True)
        changes.append(Change(name, path, old, new))
    return changes


def save_backup(changes):
    # Publish a complete backup before editing the first destination.
    if STATE.exists() or STATE.is_symlink():
        sys.exit(f"Backup already present. Check local changes first at {STATE}")
    STATE.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(dir=STATE.parent))
    try:
        manifest = {}
        for change in changes:
            name = change.name
            if change.before:
                (stage / name).write_bytes(change.before.data)
            (stage / (name + ".new")).write_bytes(change.after.data)
            manifest[name] = {
                "path": str(change.target),
                "before_mode": change.before.mode if change.before else None,
                "after_mode": change.after.mode,
            }
        (stage / "manifest.json").write_text(json.dumps(manifest, indent=2))
        stage.rename(STATE)
    except BaseException:
        shutil.rmtree(stage)
        raise


def plan_undo():
    if STATE.is_symlink() or not (STATE / "manifest.json").is_file():
        sys.exit(f"No saved installation with verified targets at {STATE}")
    manifest = json.loads((STATE / "manifest.json").read_text())
    if not manifest or set(manifest) - {*TOOLS, "zshrc"}:
        sys.exit("Unexpected backup manifest")
    changes = []
    for name, entry in manifest.items():
        path = destination(name)
        if str(path) != entry["path"]:
            sys.exit(f"Target changed for {name}. Expected {entry['path']}, found {path}")
        installed = File((STATE / (name + ".new")).read_bytes(), entry["after_mode"])
        original = None
        if entry["before_mode"] is not None:
            original = File((STATE / name).read_bytes(), entry["before_mode"])
        current = read_file(path)
        if current == original:
            continue  # Nothing to undo here after an interrupted apply or undo.
        if current != installed:
            sys.exit(f"Local edits or permission changes found at {path}")
        changes.append(Change(name, path, installed, original))
    return changes


def write_file(path, contents):
    if contents is None:
        path.unlink()
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temp = Path(handle.name)
        try:
            handle.write(contents.data)
            handle.flush()
            temp.chmod(contents.mode)
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def apply_changes(changes):
    done = []
    try:
        for change in changes:
            if destination(change.name) != change.target or read_file(change.target) != change.before:
                sys.exit(f"Concurrent edit at {change.target}")
            write_file(change.target, change.after)
            done.append(change)
    except BaseException:
        # Keep the backup for inspection or a retry, even if recovery fails.
        for change in reversed(done):
            if read_file(change.target) == change.after:
                write_file(change.target, change.before)
        raise


def main():
    if os.geteuid() == 0 or sys.argv[1:] not in (["check"], ["apply"], ["undo"]):
        sys.exit("Run as your user: python3 install-tools.py check|apply|undo")
    action = sys.argv[1]
    os.umask(0o077)
    lock = os.open(HOME, os.O_RDONLY)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.exit("Another maintenance command is running")
    changes = plan_undo() if action == "undo" else plan_install()
    for change in changes:
        operation = "Remove" if change.after is None else "Create" if change.before is None else "Replace"
        print(operation, change.target)
    if action != "undo" and not changes:
        print("Already installed.")
        return
    if action == "check":
        return
    if action == "apply":
        SCRIPTS.mkdir(exist_ok=True, parents=True)
        save_backup(changes)
    apply_changes(changes)
    if action == "undo":
        shutil.rmtree(STATE)
    print("Open a fresh terminal to use the current aliases.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
