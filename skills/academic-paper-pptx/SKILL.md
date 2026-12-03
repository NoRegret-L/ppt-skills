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

Read [academic integrity](references/academic-integrity.md) for the original V3.7 academic, visual and tool-first rules. Read [iteration workflow](references/iteration-workflow.md) before authoring or modifying the HTML deck.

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
- For V3.7-style ordered content plans, run `python scripts/qa_academic_source.py source.json evidence.json` before layout; optionally pass `--fragments extracted.json` after independently extracting ordered slide blocks. See academic-integrity.md for the format. Field-level validation does not replace reading the original paper.

### 3. HTML-first design

Use semantic HTML with one stable slide root per page. Required metadata:
- `data-slide-id`: stable slide identity.
- `data-source-id`: traceability to paper sections, figures, tables, or evidence-ledger entries.
- `data-equation-id`: equation manifest key when applicable.

Use `references/academic-theme.css`. Default to 16:9, white canvas, high information density, clear hierarchy, conclusion-led headings, and restrained semantic emphasis. Use color only where it encodes meaning. Do not add shadows or decorative panels by default.

### 4. Visual iteration and approval

Follow [iteration workflow](references/iteration-workflow.md). Use a dedicated source directory, stable .slide IDs, browser review, Git history, source snapshots, page locks, explicit user approval and a frozen source receipt. Re-render affected pages; shared resources or slide order changes require full review. Do not export during routine HTML design rounds. Run scripts/deck_state.py verify against the frozen receipt immediately before conversion, and work only on a separate export copy.

### 5. Editable PPTX export

Use the upstream converter:
```bash
git clone https://github.com/Hasasasa/html-to-editable-pptx.git .tools/html-to-editable-pptx
git -C .tools/html-to-editable-pptx checkout --detach 17c1dbb76e958543dc2741a7d50ca374354f33b7
python .tools/html-to-editable-pptx/convert.py path/to/export-copy/deck.html --out path/to/output/deck.pptx
```

Install dependencies and Chromium as documented upstream. Do not assume every CSS feature maps to native PowerPoint objects. Text and simple geometry should remain editable; unsupported decoration may be locally rasterized. Review upstream's CSS support matrix before relying on a feature.

### 6. Native equation preservation

- Maintain an equation manifest containing stable ID, original LaTeX, source location, and intended display.
- Never treat an equation screenshot/SVG as equivalent to editable OfficeMath.
- For native operations probe OfficeCLI first, as specified in academic-integrity.md. Where conversion cannot preserve native OfficeMath, use independently verified native equation insertion tooling if available. The adapted V3.7 scripts/native_office_math.py helper requires Pandoc, lxml and python-pptx; verify the exact formula and geometry on a working copy before use. It does not automatically replace HTML equation placeholders or guarantee correct visual rendering. Otherwise report the unmet requirement and do not claim complete delivery.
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

Run scripts/qa_pptx_objects.py output.pptx --manifest expected.json for native object and explicit shadow checks. The expected manifest contains slides in presentation order, each with text (required editable text snippets) and equations (exact expected native equation object names), e.g. {"slides":[{"text":["Conclusion"],"equations":["eq-01"]}]}. Generate expectations from the approved source, not the converted output. This conservative structural gate does not certify layout, semantic equation correctness or openability in PowerPoint. Inspect actual rendering and perform remaining gates independently.

Deliver the approved HTML source, editable PPTX, evidence/figure/equation manifests, approval receipt, and QA report when available.

## Unsupported requests

For direct PPTX generation/editing, existing decks where HTML round-tripping risks object loss, or unsupported native OOXML features, verify that an appropriate available tool can satisfy the requirements before proceeding. Do not assume this skill includes a separate native-direct writer.

If no verified tool is available, report the limitation, preserve the source deck, and deliver only the supported artifacts with unmet requirements clearly identified. Never silently downgrade to slide screenshots.

## Scope and safety

Do not overwrite an existing source deck. Create a new output or explicit working copy. Do not run arbitrary embedded scripts from untrusted HTML. Inspect external assets and links before conversion.
