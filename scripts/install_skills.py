"""Install skills into an agent's skills directory in the Agent Skills layout.

The repository keeps numbered folders such as `skills/015-availability/` for
ordering. The Agent Skills format requires each folder name to equal the
frontmatter `name`, so installation copies each skill to `<dest>/<slug>/`,
for example `<dest>/availability/SKILL.md`, with its `references/` directory.
"""

import argparse
import shutil
import sys
from pathlib import Path

from _common import ROOT, frontmatter, load_skill_entries, select_ids, skill_path


def installed_name(path):
    """Return the frontmatter name of an installed skill directory, or None."""
    manifest = path / "SKILL.md"
    if not manifest.is_file():
        return None
    try:
        return frontmatter(manifest.read_text(encoding="utf-8"))[0].get("name")
    except (ValueError, OSError):
        return None


def plan(root, dest, only=None):
    """Return (source_dir, target_dir, slug) for every selected authored skill."""
    entries = load_skill_entries(root)
    selected = select_ids(only, entries)
    items = []
    for row in entries:
        source = skill_path(root, row)
        if row["id"] in selected and source.is_file():
            items.append((source.parent, dest / row["slug"], row["slug"]))
    return items


def install(root, dest, only=None, force=False, dry_run=False):
    """Copy skills; refuse to replace anything that is not the same installed skill."""
    items = plan(root, dest, only)
    errors = []
    for _, target, slug in items:
        if target.exists():
            if not force:
                errors.append(f"{target} exists; pass --force to replace it")
            elif installed_name(target) != slug:
                errors.append(f"{target} is not an installed '{slug}' skill; refusing to replace it")
    if errors:
        return errors, 0
    for source, target, _ in items:
        if dry_run:
            continue
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    return [], len(items)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dest", type=Path, required=True,
                        help="Agent skills directory, such as ~/.claude/skills or .agents/skills")
    parser.add_argument("--only", help="Comma-separated catalogue ids (0 is the selector); default installs all")
    parser.add_argument("--force", action="store_true", help="Replace previously installed copies of the same skills")
    parser.add_argument("--dry-run", action="store_true", help="Report what would be installed without writing")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    dest = args.dest.expanduser().resolve()
    try:
        errors, count = install(args.root.resolve(), dest, args.only, args.force, args.dry_run)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        raise SystemExit(1)
    verb = "Would install" if args.dry_run else "Installed"
    print(f"{verb} {count} skill(s) into {dest}")


if __name__ == "__main__":
    sys.exit(main())
