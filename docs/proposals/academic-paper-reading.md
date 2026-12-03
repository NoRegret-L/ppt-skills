# Proposal: academic-paper-reading

Status: planned; not implemented, not discoverable, and not installable.

## Scope

Help a researcher understand a paper deeply without requiring presentation generation. The implementation, tool selection, and output schema remain subject to a later design review.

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
- Only then create skills/academic-paper-reading/SKILL.md and update the catalog.
