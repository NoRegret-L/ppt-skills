---
name: academic-paper-pptx
description: Create, revise, and deliver evidence-grounded academic paper presentations using HTML-first authoring and editable PPTX export. Preserve source provenance, native OfficeMath requirements, and structural and visual QA; report unsupported conversion or editing requests.
---

# Academic Paper PPTX

## Operating contract

- Use HTML-first authoring and editable PPTX export.
- Follow **删旧规新**: do not remove a quality gate unless its replacement is implemented and tested.
- Do not invent paper claims, results, citations, figure provenance, or equations.
- Separate source-derived facts, interpretation, and recommendations.
- Preserve confirmed user decisions. Do not re-ask settled Grill-me questions unless the project premise changes.
- Keep original HTML and source assets immutable. Iterate on an audited copy.

## Workflow

### 1. Intake and decision lock

For a new deck, identify audience, purpose, source materials, language, target duration, institutional identity, and delivery format. Use Grill-me for unresolved high-impact choices only. Record decisions in a project manifest.

For an existing deck, inspect its structure and preserve the established visual language unless asked to redesign it.

### 2. Evidence and narrative

- Build an evidence ledger mapping every substantive claim to a source location.
- Extract the paper's problem, gap, hypothesis, method, mechanism, experiments, findings, limitations, and implications.
- Plan natural pages by argument units, not a fixed slide count.
- Prefer conclusion-led titles that state the page's supported takeaway.
- Keep figure source, paper page/figure number, crop provenance, and content hash in the manifest.
- Do not silently fill gaps with general knowledge.

### 3. HTML-first design

Use semantic HTML with one stable slide root per page. Required metadata:
- `data-slide-id`: stable slide identity.
- `data-source-id`: traceability to paper sections, figures, tables, or evidence-ledger entries.
- `data-equation-id`: equation manifest key when applicable.

Use `references/academic-theme.css`. Default to 16:9, white canvas, high information density, clear hierarchy, conclusion-led headings, and restrained semantic emphasis. Use color only where it encodes meaning. Do not add shadows or decorative panels by default.

### 4. Visual iteration

1. Render HTML at presentation dimensions.
2. Inspect contact sheet and representative dense pages.
3. Fix overflow, alignment, font fallback, contrast, and source attribution in the audited copy.
4. Re-render only changed slides when supported.
5. Keep a concise change log; do not introduce arbitrary design constants without a visual or semantic rationale.

### 5. Editable PPTX export

Use the upstream converter:
```bash
git clone https://github.com/Hasasasa/html-to-editable-pptx.git .tools/html-to-editable-pptx
python .tools/html-to-editable-pptx/convert.py path/to/deck.audited.html --out path/to/deck.pptx
```

Install dependencies and Chromium as documented upstream. Do not assume every CSS feature maps to native PowerPoint objects. Text and simple geometry should remain editable; unsupported decoration may be locally rasterized. Review upstream's CSS support matrix before relying on a feature.

### 6. Native equation preservation

- Maintain an equation manifest containing stable ID, original LaTeX, source location, and intended display.
- Never treat an equation screenshot/SVG as equivalent to editable OfficeMath.
- Where conversion cannot preserve native OfficeMath, use independently verified native equation insertion tooling if available. Otherwise report the unmet requirement and do not claim complete delivery.
- Verify native equation objects in the exported PPTX (OOXML OfficeMath elements), their expected mapping/count, and representative rendered appearance after insertion. Report checks that cannot be performed.

### 7. QA and delivery

Required gates:
- Evidence/source mapping complete.
- Natural pagination and conclusion-title checks.
- Figure provenance checks.
- HTML overflow and slide-root checks.
- PPTX opens and has expected slide count.
- Text remains editable on representative pages.
- Native OfficeMath checks for required equations.
- No-shadow policy and language checks.
- Rendered representative pages reviewed; report unrendered/untested cases explicitly.

Deliver HTML source, editable PPTX, evidence/figure/equation manifests, and QA report when available.

## Unsupported requests

For direct PPTX generation/editing, existing decks where HTML round-tripping risks object loss, or unsupported native OOXML features, verify that an appropriate available tool can satisfy the requirements before proceeding. Do not assume this skill includes a separate native-direct writer.

If no verified tool is available, report the limitation, preserve the source deck, and deliver only the supported artifacts with unmet requirements clearly identified. Never silently downgrade to slide screenshots.

## Scope and safety

Do not overwrite an existing source deck. Create a new output or explicit working copy. Do not run arbitrary embedded scripts from untrusted HTML. Inspect external assets and links before conversion.
