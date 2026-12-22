"""Check distribution files and exercise installations outside the source tree."""
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import build, install

NAME = build.SOURCE.name


def run(script, *args, cwd):
    return subprocess.run([sys.executable, "-B", str(script), *args], cwd=cwd,
                          text=True, capture_output=True, check=False)


def snapshot(root):
    return {f.relative_to(root).as_posix(): f.read_bytes()
            for f in root.rglob("*") if f.is_file()}


class Distributions(unittest.TestCase):
    def test_license_is_preserved_in_every_distribution(self):
        license_bytes = (ROOT / "LICENSE").read_bytes()
        self.assertTrue(license_bytes.startswith(b"MIT License\n\nCopyright (c) 2026 Bismaajih\n"))
        for folder in (build.SOURCE, build.PORTABLE):
            self.assertEqual((folder / "LICENSE").read_bytes(), license_bytes)
        metadata = (build.SOURCE / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
        self.assertIn("license: MIT", metadata.splitlines())
        self.assertTrue((build.PORTABLE / "PRD-Architect.md").read_bytes().endswith(license_bytes))
        with ZipFile(build.PORTABLE / f"{NAME}.zip") as archive:
            self.assertEqual(archive.read(f"{NAME}/LICENSE"), license_bytes)

    def test_reproducible_build(self):
        result = run(ROOT / "tools/build.py", "--check", cwd=ROOT.parent)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(build.bundle(), build.bundle())

    def test_text_clients_need_no_local_resources(self):
        guide = (build.PORTABLE / "PRD-Architect.md").read_text(encoding="utf-8")
        short = (build.PORTABLE / "prompt.txt").read_text(encoding="utf-8")
        self.assertTrue(0 < len(short) <= 1500)
        for text in (short, guide):
            self.assertNotRegex(text, r"\]\([^)]*\)|(?:references|assets|scripts)/|[A-Z]:\\")
            self.assertNotIn("check_trace.py", text)
            self.assertNotIn("SKILL.md", text)
        for ref in ("discovery", "review", "handoff"):
            content = (build.SOURCE / f"references/{ref}.md").read_text(encoding="utf-8")
            self.assertIn(content.split("\n\n")[1].strip(), guide)
        self.assertIn((build.SOURCE / "assets/prd.md").read_text(encoding="utf-8").strip(), guide)

    def test_zip_is_one_complete_package(self):
        with TemporaryDirectory() as tmp, ZipFile(build.PORTABLE / f"{NAME}.zip") as archive:
            self.assertIsNone(archive.testzip())
            self.assertCountEqual(archive.namelist(), [f"{NAME}/{name}" for name in build.FILES])
            self.assertIn(f"{NAME}/SKILL.md", archive.namelist())
            for member in archive.namelist():
                self.assertNotIn("..", member.split("/"))
                self.assertNotIn("\\", member)
            archive.extractall(tmp)
            self.assert_runnable(Path(tmp) / NAME)

    def assert_runnable(self, root):
        copied = snapshot(root)
        self.assertEqual(copied, {name: (build.SOURCE / name).read_bytes() for name in build.FILES})
        for file in root.rglob("*.md"):
            for ref in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
                target = (file.parent / ref).resolve()
                self.assertTrue(target.is_relative_to(root.resolve()) and target.is_file(), ref)
        result = run(root / "scripts/check_trace.py", root / "references/example.md",
                     "--handoff", cwd=root.parent)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(snapshot(root), copied)

    def test_global_and_project_mappings(self):
        self.assertEqual(install.folders(["shared", "claude", "shared"], Path("home")),
                         [Path("home/.agents/skills") / NAME, Path("home/.claude/skills") / NAME])
        self.assertEqual(install.folders(["copilot", "opencode"], Path("repo"), project=True),
                         [Path("repo/.github/skills") / NAME, Path("repo/.opencode/skills") / NAME])

    def test_install_from_another_directory_and_repeat(self):
        with TemporaryDirectory(prefix="prd test ") as tmp:
            base = Path(tmp)
            targets = list(install.PROJECT)
            result = run(ROOT / "tools/install.py", *targets, "--project", tmp, "--dry-run", cwd=base)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(list(base.iterdir()))
            for _ in range(2):
                result = run(ROOT / "tools/install.py", *targets, "--project", tmp, cwd=base)
                self.assertEqual(result.returncode, 0, result.stderr)
            for folder in install.folders(targets, base, project=True):
                self.assert_runnable(folder)

    def test_custom_destination_and_conflict_preflight(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            parent = base / ".claude" / "skills"
            result = run(ROOT / "tools/install.py", "--dest", parent, cwd=base)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assert_runnable(parent / NAME)
            (parent / NAME / "SKILL.md").write_text("local changes", encoding="utf-8")
            before = snapshot(base)
            result = run(ROOT / "tools/install.py", "shared", "claude", "--project", tmp, cwd=base)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(snapshot(base), before)
            self.assertFalse((base / ".agents").exists())

    def test_invalid_input_causes_no_writes(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            for args in ((), ("unknown",), ("shared", "--dest", tmp),
                         ("gemini", "--project", "missing")):
                with self.subTest(args=args):
                    result = run(ROOT / "tools/install.py", *args, cwd=base)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertFalse(list(base.iterdir()))


if __name__ == "__main__":
    unittest.main()
