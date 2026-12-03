# Repository architecture

This is the source of truth for repository-wide structure and dependency invariants. [AGENTS.md](AGENTS.md) defines agent behavior; [development guide](docs/skill-development.md) defines implementation and verification procedures.

## Boundaries and dependency direction

| Location | Responsibility |
| --- | --- |
| skills/<name>/ | One independently installable skill, with a root SKILL.md and its own runtime resources |
| docs/proposals/ | Unimplemented designs; never discoverable as skills |
| docs/ | Repository documentation, roadmap, and structural debt register |
| tests/<name>/ | Skill-specific repository-side evaluations and fixtures, when needed |
| tools/ | Repository-only maintenance tools and their tests |
| .github/ | CI and contribution workflow |

- A published skill's name and directory must match the Agent Skills specification. The only tracked SKILL.md files are direct children of skill directories under skills/. Each tracked directory under skills/ must have a root SKILL.md.
- A skill's runtime resources must be contained in that skill; no symlinks, gitlinks, implicit sibling imports, or repository-relative runtime dependencies outside it. External tools may be used only through documented, verifiable interfaces. Repository tests and maintenance tools may inspect skills, never the reverse.
- Optional cross-skill handoffs use documented, independently usable artifacts; no mandatory cross-skill invocation. Introduce shared runtime infrastructure only when real consumers demonstrate the need and standalone delivery is verified.
- The README catalog links exactly once to every implemented skill using a relative link of the form skills/<name>/SKILL.md. Planned skills link to proposals instead.
- Preserve public names, install paths, output contracts, evidence provenance, and quality gates. A removal or migration needs a verified equivalent or explicit approval and documented impact. Do not add speculative abstraction, redundant rules, or arbitrary weights.

## Enforcement

The repository-specific checker in tools/check_architecture.py verifies required governance files, tracked skill layout, absence of symlinks/gitlinks in skills, and README catalog consistency. The official skills-ref validator verifies the skill format. CI also retains syntax and PPT policy checks. Semantic dependencies hidden in code or prose, source fidelity, behavior, and actual installation are review/test responsibilities; the structural checker is not a proof of those properties.

## Continuous improvement

Follow the task-entry and exit rules in AGENTS.md. Prefer eliminating root causes and reducing duplicate sources of truth over superficial reformatting. Record unresolved, actionable findings in [the structural debt register](docs/structural-debt.md); do not create entries just to meet a quota.
