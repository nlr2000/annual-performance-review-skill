#!/usr/bin/env python3
"""Build every version of the skill from the one master file.

    python3 build.py

Reads  src/instructions.md
Writes dist/claude/performance-review/SKILL.md   (Claude skill)
       dist/claude/performance-review.zip         (upload to Claude)
       dist/copilot/instructions.txt              (Microsoft Copilot agent)
       dist/gemini/instructions.txt               (Gemini Gem)
       dist/prompt/copy-prompt.txt                (paste into any assistant)
       dist/shared/impact-questions.md            (shared with Business Impact Discovery)

Blocks marked <!-- only: NAME --> ... <!-- /only --> are kept only in the
version called NAME. Everything else is shared, so the versions stay in step.
"""
import pathlib
import re
import sys
import zipfile

REPO_URL = "https://github.com/nlr2000/performance-review-skill"
COPILOT_LIMIT = 8000  # Copilot agent instructions box limit, in characters

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src" / "instructions.md"
DIST = ROOT / "dist"
ONLY = re.compile(r"<!-- only: (\w+) -->\n(.*?)<!-- /only -->\n?", re.S)

SKILL_FRONTMATTER = """---
name: performance-review
description: Helps an employee write their annual self-review. Use when someone asks for help with a performance review, self-review, self-assessment or year-end review. Finds wins from the review period, tags credit, sizes impact, maps wins to goals, and writes into the company's own template with sources in an appendix.
license: MIT
---

"""

PROMPT_HEADER = (
    "Please act as the assistant described below for this whole chat. "
    "Start with Step 1 now.\n\n"
)


def render(text: str, target: str) -> str:
    def keep(m):
        return m.group(2) if m.group(1) == target else ""
    out = ONLY.sub(keep, text).replace("{{REPO_URL}}", REPO_URL)
    return re.sub(r"\n{3,}", "\n\n", out).strip() + "\n"


def plain(md: str) -> str:
    """Strip markdown headings marks for text boxes that don't render markdown."""
    return re.sub(r"^#+ ", "", md, flags=re.M)


def write(path: pathlib.Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)} ({len(text):,} chars)")


def main() -> int:
    master = SRC.read_text(encoding="utf-8")

    skill = SKILL_FRONTMATTER + render(master, "claude")
    write(DIST / "claude" / "performance-review" / "SKILL.md", skill)
    zpath = DIST / "claude" / "performance-review.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("performance-review/SKILL.md", skill)
        z.write(ROOT / "LICENSE", "performance-review/LICENSE")
    print(f"wrote {zpath.relative_to(ROOT)}")

    copilot = plain(render(master, "copilot"))
    write(DIST / "copilot" / "instructions.txt", copilot)
    write(DIST / "gemini" / "instructions.txt", plain(render(master, "gemini")))
    write(DIST / "prompt" / "copy-prompt.txt", PROMPT_HEADER + render(master, "prompt"))

    # The impact question set, on its own, for reuse by Business Impact Discovery.
    section = master[master.index("## Impact questions"):]
    write(DIST / "shared" / "impact-questions.md", "# " + section[3:].strip() + "\n")

    if len(copilot) > COPILOT_LIMIT:
        print(f"ERROR: Copilot version is {len(copilot)} chars, over {COPILOT_LIMIT}.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
