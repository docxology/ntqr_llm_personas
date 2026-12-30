"""Relative Markdown link integrity for tracked docs and outputs."""

from __future__ import annotations

import re
import subprocess
import urllib.parse
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
_INLINE_CODE_RE = re.compile(r"`[^`]*`")


def _tracked_markdown() -> list[Path]:
    output = subprocess.run(
        ["git", "-C", str(_PROJECT_ROOT), "ls-files", "*.md"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return [_PROJECT_ROOT / line for line in output.splitlines() if line]


def _broken_links() -> list[str]:
    broken: list[str] = []
    for source in _tracked_markdown():
        text = source.read_text(encoding="utf-8", errors="ignore")
        in_fence = False
        for number, line in enumerate(text.splitlines(), start=1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            line = _INLINE_CODE_RE.sub("", line)
            for match in _LINK_RE.finditer(line):
                raw = match.group(1).strip()
                if raw.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target = urllib.parse.unquote(raw.split("#", 1)[0].strip())
                if (
                    not target
                    or "<" in target
                    or ">" in target
                    or target.startswith("{")
                ):
                    continue
                if not (source.parent / target).exists():
                    broken.append(
                        f"{source.relative_to(_PROJECT_ROOT)}:{number}: {raw}"
                    )
    return broken


def test_verification_guide_has_one_portable_path_and_full_routine():
    guide = _PROJECT_ROOT / "docs" / "verification.md"
    names = (
        path.relative_to(_PROJECT_ROOT).as_posix()
        for path in _tracked_markdown()
    )
    matches = [
        name for name in names if name.casefold() == "docs/verification.md"
    ]
    assert matches == ["docs/verification.md"]
    text = guide.read_text(encoding="utf-8")
    for command in (
        ".venv/bin/python -m pytest tests/",
        ".venv/bin/python -m pytest python/",
        ".venv/bin/ruff check scripts tests",
        "scripts/manuscript/render.py --check",
        "scripts/sim/synthetic_recovery_study.py",
    ):
        assert command in text


def test_tracked_markdown_relative_links_resolve():
    broken = _broken_links()
    assert broken == [], "Broken relative Markdown links:\n" + "\n".join(
        broken
    )
