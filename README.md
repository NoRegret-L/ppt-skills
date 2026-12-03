# Research Skills (ppt-skills)

A monorepo for independent, evidence-grounded research Agent Skills: paper reading, academic presentations, and future research workflows. The repository name and existing installation paths remain unchanged during this migration.

## Skill catalog

| Skill | Status | Purpose |
| --- | --- | --- |
| [academic-paper-pptx](skills/academic-paper-pptx/SKILL.md) | Implemented workflow | Evidence-grounded, editable academic presentations |
| [academic-paper-reading](docs/proposals/academic-paper-reading.md) | Planned; not installable | Source-grounded paper understanding and critical analysis |

The [OfficeCLI V3.7 legacy boundary](skills/academic-paper-officecli-legacy/README.md) is a migration note, not an installable skill. Its original scripts and fixtures have not yet been committed.

## Academic paper presentations

1. **HTML-first (default):** evidence ledger → natural pagination → semantic HTML/CSS → visual iteration → editable PPTX conversion → structural and visual QA.
2. **Native-direct (fallback):** use the V3.7 OfficeCLI/PPTX writer for existing-deck edits, unsupported conversion features, or explicit direct-PPTX requests, when the required legacy tooling is available.

## Principles

- Preserve source evidence, citations, figure provenance, and stable slide/object IDs.
- Keep text editable; do not rasterize entire slides.
- Use local snapshots only for effects that cannot be represented as native PPT objects.
- Never claim native editability for SVG/raster equation images.
- Keep source HTML immutable; iterate on an audited working copy.
- Preserve V3.7 QA gates. Remove a rule only when an equivalent or stronger replacement is implemented and tested.
- Skills are independently installable. Exchange optional, documented artifacts rather than requiring sibling skills.

## External converter

The default HTML-to-PPTX adapter targets [Hasasasa/html-to-editable-pptx](https://github.com/Hasasasa/html-to-editable-pptx), an MIT-licensed project. Its upstream CLI and compatibility matrix are authoritative; this repository does not vendor or fork the converter.

## Maintenance

- [Development guide](docs/skill-development.md)
- [Roadmap](docs/roadmap.md)
- [Agent contributor rules](AGENTS.md)

CI validates all implemented skills against the Agent Skills specification, checks Python syntax, and runs PPT-specific policy checks for relevant pull requests and pushes to main. Full browser conversion and Office rendering remain separate integration checks requiring Chromium and/or Office/LibreOffice; fast CI does not certify rendering or native OfficeMath.
