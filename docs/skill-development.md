# Skill development

Use the [Agent Skills specification](https://agentskills.io/specification) and its [reference validator](https://github.com/agentskills/agentskills/tree/main/skills-ref).

## Layout

- skills/<name>/SKILL.md: implemented, discoverable skill; the directory name must equal the frontmatter name.
- Optional scripts/, references/, assets/ belong inside the skill so a standalone installation works.
- docs/proposals/: drafts and requirements only; do not create placeholder SKILL.md files.
- tests/<name>/: repository-side fixtures and evaluations when implemented.
- The existing skills/academic-paper-officecli-legacy/ is a documented compatibility exception without SKILL.md; preserve its path and do not publish it as a skill.

## Contribution gates

1. Define the task, positive and negative trigger examples, expected outputs, and failure behavior. Search existing implementations before building new components.
2. Implement only required resources. Keep sibling skills optional; avoid repository-relative runtime dependencies outside the installed skill. Cite source locations and distinguish evidence from interpretation.
3. Run fast validation locally from repository root:

```bash
python -m pip install -r requirements-ci.txt
for skill in skills/*/SKILL.md; do
  skills-ref validate "$(dirname "$skill")" || exit 1
done
python - <<'PY'
import ast
from pathlib import Path
for path in Path("skills").rglob("*.py"):
    ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
PY
```

4. For behavioral changes, include positive/negative trigger cases, task-specific acceptance checks, and regressions against the previous version. Report model/configuration and raw metrics separately; do not introduce arbitrary aggregate weights.
5. Update the README catalog, document breaking changes, and review independent installation before release. Preserve prior behavior or explicitly document a tested replacement.

## CI design

The existing academic-pptx-quality / fast-checks check name remains stable during migration. One workflow runs on every PR and push to main. All published skill definitions and Python syntax are checked; the existing required PPT/legacy files remain mandatory. PPT-specific policy checks run for relevant PR changes, all pushes, or when the diff cannot be computed. PR concurrency cancels superseded runs. The validator is pinned to a reviewed upstream commit; transitive dependencies are not yet fully locked.

Rendering, actual OfficeMath object QA, and model-driven behavioral evaluations are not part of the fast gate. Run them for affected behavior before release and disclose any unavailable tooling.
