---
name: academic-paper-pptx
description: Create, revise, and deliver evidence-grounded academic paper presentations. Default to HTML-first authoring and editable PPTX export; preserve native OfficeMath and V3.7 QA requirements. Use native-direct mode for explicit requests, legacy deck edits, or unsupported conversion features.
---

# Academic Paper PPTX

## Operating contract

- Default to HTML-first authoring; retain native-direct PPTX as a supported fallback.
- Follow **删旧规新**: do not delete a V3.7 capability unless its replacement is implemented and tested.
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
- Where conversion cannot preserve native OfficeMath, insert equations using V3.7 OfficeMath tooling after export.
- Run legacy equation-object and visual QA gates after insertion.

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

## Native-direct fallback

Use V3.7 native-direct workflow when:
- the user explicitly asks for direct PPTX generation/editing;
- editing an existing PPTX where HTML round-tripping risks object loss;
- required objects/features are outside the converter's supported matrix;
- OfficeMath or other native OOXML requirements cannot be safely restored after conversion.

Fallback must retain V3.7 policy gates, provenance checks, and QA. Never silently downgrade to slide screenshots.

## Scope and safety

Do not overwrite an existing source deck. Create a new output or explicit working copy. Do not run arbitrary embedded scripts from untrusted HTML. Inspect external assets and links before conversion.
