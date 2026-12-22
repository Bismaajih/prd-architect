"""Install PRD Architect from this checkout. No network, shell, or config changes."""
import argparse
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

if __package__:
    from .build import FILES, SOURCE
else:
    from build import FILES, SOURCE

# Prefer the shared path when the client supports it.
USER = {
    "shared": ".agents/skills",
    "claude": ".claude/skills",
    "gemini": ".gemini/skills",
    "copilot": ".copilot/skills",
    "opencode": ".config/opencode/skills",
}
PROJECT = {**USER, "copilot": ".github/skills", "opencode": ".opencode/skills"}


def folders(targets, base, project=False):
    mapping = PROJECT if project else USER
    return [base / mapping[key] / SOURCE.name for key in dict.fromkeys(targets)]


def status(dest):
    if dest.is_symlink() or getattr(dest, "is_junction", lambda: False)():
        raise FileExistsError(f"Refusing to change a linked skill: {dest}")
    if not dest.exists():
        return "new"
    if dest.is_dir() and all(
        (dest / name).is_file() and (dest / name).read_bytes() == (SOURCE / name).read_bytes()
        for name in FILES
    ):
        return "current"
    raise FileExistsError(f"Different installation at {dest}. Compare it first. Nothing overwritten.")


def install(destinations, dry_run=False):
    # Preflight every requested destination before creating any files.
    plan = [(path, status(path)) for path in destinations]
    for dest, state in plan:
        if state == "current" or dry_run:
            print(f"{state}: {dest}")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=dest.parent, prefix=".prd-stage-") as tmp:
            staged = Path(tmp) / SOURCE.name
            for name in FILES:
                source = SOURCE / name
                if source.is_symlink() or not source.resolve().is_relative_to(SOURCE.resolve()):
                    raise ValueError(f"Unexpected package path: {source}")
                target = staged / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
            if status(dest) != "new":
                raise FileExistsError(f"Destination appeared during installation: {dest}")
            staged.rename(dest)
        print(f"installed: {dest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("targets", nargs="*", metavar="TARGET",
                        help="one or more of " + ", ".join(USER))
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--project", type=Path, help="install into an existing project directory")
    scope.add_argument("--dest", type=Path, help="custom skills parent directory instead of TARGET")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.dest:
        if args.targets:
            parser.error("choose either TARGET or --dest")
        paths = [args.dest.expanduser().absolute() / SOURCE.name]
    else:
        if not args.targets or any(key not in USER for key in args.targets):
            parser.error("select a target from " + ", ".join(USER) + " or use --dest")
        base = args.project.expanduser().absolute() if args.project else Path.home()
        if not base.is_dir():
            parser.error(f"Directory not found: {base}")
        paths = folders(args.targets, base, bool(args.project))
    try:
        install(paths, args.dry_run)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
