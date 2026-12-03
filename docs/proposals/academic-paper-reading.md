# Proposal: academic-paper-reading

Status: accepted design; V1.1 lightweight implementation preview in the skill directory. Stable publication remains blocked by the acceptance criteria below.

## Scope

Help a researcher understand a paper deeply without requiring presentation generation. Approved 2026-12-03: Chinese chat-first full deep reading, depth proportional to the method, key mechanism equations plus optional hand calculation, native original-figure handling with optional mature tools, independent of PPT without a frozen handoff schema.

## Intended capabilities

- Trace problem motivation, gap, hypotheses, and contributions to paper locations.
- Explain methods and equations step by step, distinguishing author claims from derived interpretation and identifying unstated assumptions.
- Relate experimental comparisons and ablations to the claims they actually support; distinguish limitations from speculation.
- Flag unavailable source pages, figures, tables, or equations instead of filling gaps with invented evidence.

## Optional handoff

The future reading skill may produce a human-readable analysis and machine-readable evidence ledger for the PPT skill. Do not freeze a schema or make the PPT skill depend on the reader before real fixtures and consumers exist. The PPT workflow must retain direct source intake.

## Acceptance criteria before publication

- Positive reading requests and negative PPT-only requests are evaluated.
- Source attribution, equations, numerical claims, and uncertainty are checked against representative papers.
- Standalone operation without the PPT skill is verified.
- Baselines and regressions are documented without arbitrary composite scores.
- Only after these checks promote the implementation preview to a verified stable release. The user approved implementation on main; preview status makes the outstanding checks explicit and does not waive the release gates. See the repository evaluation protocol.

## Implementation choices

Reconstruct actual data dependencies and separate training/inference before narrating; cite original figures and local evidence. Upstream research: [paper-reading-skill](https://github.com/xiaofengShi/paper-reading-skill), [precision paper reading](https://github.com/xy-lo/paper-reading-skill), [PDFFigures 2.0](https://github.com/allenai/pdffigures2), [PyMuPDF page rendering](https://pymupdf.readthedocs.io/en/latest/page.html#Page.get_pixmap). These are references and optional tools, not copied implementations or vendored dependencies. Prefer prompt-only orchestration plus available mature extraction tools rather than new parsers or a mandatory HTML renderer. Benefits: low dependency and maintenance cost, local scope. Residual risks: model errors, version mismatch, unavailable image rendering, upstream compatibility/license constraints; address via source checks and separate evaluation. No arbitrary scoring weights or new hyperparameters.

## V1.1 chat-first consolidation

User requested minimal context for ChatGPT chat. Merge the core rules from the five runtime references into one Chinese SKILL.md; remove the redundant reference files, not the reading/figure/evidence/phase quality contract. The detailed V1.0 reference instructions remain available in Git history at `2dfe37c9f8b6c2b2eb0f8652a1d4c890f0262b5a` for regression review, not runtime loading. Agent Skills supports concise self-contained skills; no new framework or dependencies are needed. Impact is local to reading. Benefit: smaller instruction payload and no additional reference reads. Risk: compression may reduce compliance with nuanced checks, so stable promotion still requires behavioral comparison with V1.0 and the original baseline. See evaluation protocol.
