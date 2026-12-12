#!/usr/bin/env python3
"""Copy the portable skill into a Codex or Claude Code skills directory."""
import argparse
from contextlib import ExitStack
from datetime import datetime
from pathlib import Path
import shutil
import tempfile

NAME = "exam-prep"
SOURCE = Path(__file__).resolve().parents[1] / "skills" / NAME


def destinations(tool, dest=None, home=None):
    home = Path(home) if home else Path.home()
    if dest:
        if tool == "both":
            raise ValueError("--dest requires a single --tool.")
        return [Path(dest).expanduser().resolve() / NAME]
    roots = {"codex": home / ".agents" / "skills", "claude": home / ".claude" / "skills"}
    return [roots[key] / NAME for key in (("codex", "claude") if tool == "both" else (tool,))]


def check_target(target, update):
    resolved = target.resolve()
    if resolved == SOURCE or SOURCE in resolved.parents or resolved in SOURCE.parents:
        raise ValueError("Destination must be separate from the skill source.")
    if target.is_symlink() or resolved != target.parent.resolve() / target.name:
        raise ValueError(f"Refusing to replace a linked destination: {target}")
    if not target.exists():
        return
    if not update:
        raise FileExistsError(f"Already exists: {target}. Use --update to back it up and replace it.")
    entry = target / "SKILL.md"
    if not entry.is_file() or entry.is_symlink():
        raise ValueError(f"Missing regular SKILL.md in {target}")
    lines = entry.read_text(encoding="utf-8-sig").splitlines()
    if lines[:1] != ["---"] or "---" not in lines[1:]:
        raise ValueError(f"Missing skill front matter in {entry}")
    header = lines[1:lines.index("---", 1)]
    if f"name: {NAME}" not in header:
        raise ValueError(f"Cannot identify an exam-prep installation in {target}")


def backup_installation(target, rollback):
    # Keep old SKILL.md files outside the auto-discovered skills directory.
    root = target.parent.parent / "exam-prep-backups"
    root.mkdir(exist_ok=True)
    if root.is_symlink() or root.resolve() != root.parent.resolve() / root.name:
        raise ValueError(f"Refusing to store a backup in a linked directory: {root}")
    prefix = datetime.now().strftime("%Y%m%d-%H%M%S-")
    folder = Path(tempfile.mkdtemp(dir=root, prefix=prefix))
    backup = folder / NAME
    try:
        target.rename(backup)
    except OSError:
        folder.rmdir()
        raise

    def restore():
        backup.rename(target)
        folder.rmdir()

    rollback.callback(restore)
    return backup


def install(targets, update=False):
    if not (SOURCE / "SKILL.md").is_file():
        raise FileNotFoundError(f"Skill source missing: {SOURCE}")
    for target in targets:
        check_target(target, update)

    staged = {}
    backups = {}
    with ExitStack() as cleanup, ExitStack() as rollback:
        # Finish copying both tools before swapping either installation.
        for target in targets:
            target.parent.mkdir(parents=True, exist_ok=True)
            lock = target.parent / ".exam-prep-installing"
            try:
                lock.mkdir()
            except FileExistsError as error:
                raise FileExistsError(f"Installation already in progress or interrupted. Check {lock}") from error
            cleanup.callback(lock.rmdir)
            temp = cleanup.enter_context(tempfile.TemporaryDirectory(dir=lock))
            staged[target] = Path(temp) / NAME
            shutil.copytree(SOURCE, staged[target], ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

        for target, replacement in staged.items():
            check_target(target, update)
            if target.exists():
                backups[target] = backup_installation(target, rollback)
            replacement.rename(target)
            rollback.callback(target.rename, replacement)
        rollback.pop_all()

    for target in targets:
        if target in backups:
            print(f"Previous installation: {backups[target]}")
        print(f"Installed: {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tool", choices=("codex", "claude", "both"), required=True)
    parser.add_argument("--dest", help="Custom parent skills directory, for one tool")
    parser.add_argument("--update", action="store_true",
                        help="Back up an existing exam-prep beside the skills directory, then install")
    args = parser.parse_args()
    try:
        install(destinations(args.tool, args.dest), update=args.update)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Install failed: {error}\n")


if __name__ == "__main__":
    main()
