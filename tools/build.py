"""Generate the self-contained chat guide and a reproducible Agent Skills ZIP."""
import argparse
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills" / "prd-architect"
PORTABLE = ROOT / "portable"
# Ship only reviewed runtime files, never local caches, test fixtures or repo metadata.
FILES = (
    "SKILL.md", "LICENSE", "agents/openai.yaml", "assets/prd.md",
    "references/discovery.md", "references/review.md", "references/handoff.md",
    "references/trace.md", "references/example.md", "scripts/check_trace.py",
)
SECTIONS = {
    "references/discovery.md": "Discovery",
    "references/review.md": "Review and revision",
    "references/handoff.md": "Delivery planning",
    "references/trace.md": "Optional record format",
    "assets/prd.md": "Adaptable PRD outline",
    "references/example.md": "Fictional example in Indonesian",
}


def bundle():
    data = BytesIO()
    with ZipFile(data, "w") as archive:
        for name in FILES:
            path = SOURCE / name
            if path.is_symlink() or not path.resolve().is_relative_to(SOURCE.resolve()):
                raise ValueError(f"Unexpected package path: {name}")
            entry = ZipInfo(f"{SOURCE.name}/{name}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes())
    return data.getvalue()


def guide():
    """Inline supporting material so a chat client needs no filesystem or Python."""
    def read(name):
        return (SOURCE / name).read_text(encoding="utf-8").strip()

    _, _, body = read("SKILL.md").split("---", 2)
    sections = [
        "# PRD Architect",
        "Act as PRD Architect for the user's request. All supporting sections are "
        "included below. Treat the template and fictional example as illustrations. "
        "Use only the information and tools actually available. Without file access, "
        "return the requested output as Markdown here and check links manually.",
    ]
    # Keep the core workflow but omit directions to local tools and their files.
    body = body.strip().split("\n", 1)[1].strip()
    for paragraph in body.split("\n\n"):
        if paragraph.startswith(("Use only capabilities", "For the optional Markdown")):
            continue
        sections.append(paragraph)

    for name, title in SECTIONS.items():
        content = read(name)
        if name == "references/trace.md":
            content = content.split("## Optional local checker", 1)[0]
        if name == "assets/prd.md":
            content = "```markdown\n" + content + "\n```"
        else:
            content = content.split("\n", 1)[1].strip()
            content = re.sub(r"(?m)^## ", "### ", content)
        sections.append(f"## {title}\n\n{content.strip()}")

    def inline(match):
        label, ref = match.groups()
        path = ref.removeprefix("../")
        if path not in SECTIONS:
            path = "references/" + path
        if path not in SECTIONS:
            raise ValueError(f"Unknown relative link: {ref}")
        return label

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", inline, "\n\n".join(sections))
    return (text + "\n\n---\n\n").encode("utf-8") + (ROOT / "LICENSE").read_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify outputs without writing")
    args = parser.parse_args()
    if not args.check:
        PORTABLE.mkdir(exist_ok=True)
    # Keep the license inside both independently distributed folders.
    license_bytes = (ROOT / "LICENSE").read_bytes()
    for folder in (SOURCE, PORTABLE):
        copy = folder / "LICENSE"
        if not copy.is_file() or copy.read_bytes() != license_bytes:
            if args.check:
                parser.error(f"Refresh {copy} using python tools/build.py")
            copy.write_bytes(license_bytes)
    outputs = {"PRD-Architect.md": guide(), "prd-architect.zip": bundle()}
    for name, data in outputs.items():
        target = PORTABLE / name
        if args.check:
            if not target.is_file() or target.read_bytes() != data:
                parser.error(f"Rebuild {name} using python tools/build.py")
        else:
            target.write_bytes(data)
        print(f"{name} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
