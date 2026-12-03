"""Check repository-owned structural invariants, without network dependencies."""

from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from collections import Counter

REQUIRED = {
    "AGENTS.md", "ARCHITECTURE.md", "README.md",
    "docs/skill-development.md", "docs/structural-debt.md",
}
CATALOG_LINK = re.compile(r"\]\(skills/([^/()\s]+)/SKILL\.md\)")


def violations(entries: dict[str, str], readme: str) -> list[str]:
    """Inspect tracked paths and modes, and the README's canonical skill links."""
    errors = []
    for path in sorted(REQUIRED - entries.keys()):
        errors.append(f"missing governance file: {path}")

    skill_dirs = set()
    declared = set()
    for path, mode in sorted(entries.items()):
        parts = PurePosixPath(path).parts
        if parts[0] == "skills":
            if len(parts) < 3:
                errors.append(f"expected skill directory, not file: {path}")
                continue
            skill_dirs.add(parts[1])
            if mode not in {"100644", "100755"}:
                errors.append(f"non-regular tracked skill resource: {path}")
        if parts[-1].casefold() == "skill.md":
            if len(parts) != 3 or parts[0] != "skills" or parts[-1] != "SKILL.md":
                errors.append(f"misplaced or misnamed skill definition: {path}")
            else:
                declared.add(parts[1])

    if not declared:
        errors.append("no published skill definitions")
    for name in sorted(skill_dirs - declared):
        errors.append(f"missing skills/{name}/SKILL.md")

    links = Counter(CATALOG_LINK.findall(readme))
    for name in sorted(declared | links.keys()):
        expected = 1 if name in declared else 0
        if links[name] != expected:
            errors.append(f"README skill link count for {name}: {links[name]} (expected {expected})")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    raw = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=root)
    entries = {}
    for record in raw.decode("utf-8").split("\0"):
        if not record:
            continue
        header, path = record.split("\t", 1)
        mode, _, stage = header.split()
        if stage != "0":
            print(f"architecture: unresolved merge entry: {path}", file=sys.stderr)
            return 1
        entries[path] = mode
    readme = root / "README.md"
    errors = violations(entries, readme.read_text(encoding="utf-8") if readme.is_file() else "")
    if errors:
        for error in errors:
            print(f"architecture: {error}", file=sys.stderr)
        return 1
    print("Architecture checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
