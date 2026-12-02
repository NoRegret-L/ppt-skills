# ppt-skills

A curated monorepo for presentation-generation skills and tooling.

## Academic paper presentations

- `skills/academic-paper-pptx/SKILL.md`: default HTML-first academic presentation workflow.
- `skills/academic-paper-officecli-legacy/README.md`: V3.7 compatibility boundary and migration map.

## Production paths

1. **HTML-first (default):** evidence ledger → natural pagination → semantic HTML/CSS → visual iteration → editable PPTX conversion → structural and visual QA.
2. **Native-direct (fallback):** use the V3.7 OfficeCLI/PPTX writer for existing-deck edits, unsupported conversion features, or explicit direct-PPTX requests.

## Principles

- Preserve source evidence, citations, figure provenance, and stable slide/object IDs.
- Keep text editable; do not rasterize entire slides.
- Use local snapshots only for effects that cannot be represented as native PPT objects.
- Never claim native editability for SVG/raster equation images.
- Keep source HTML immutable; iterate on an audited working copy.
- Preserve V3.7 QA gates. Remove a rule only when an equivalent or stronger replacement is implemented and tested.

## External converter

The default HTML-to-PPTX adapter targets [Hasasasa/html-to-editable-pptx](https://github.com/Hasasasa/html-to-editable-pptx), an MIT-licensed project. Its upstream CLI and compatibility matrix are authoritative; this repository does not vendor or fork the converter.

## CI

Fast CI checks required files, policy invariants, and Python syntax. Full browser conversion and Office rendering are separate integration checks because they require Chromium and/or Office/LibreOffice.
