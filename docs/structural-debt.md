# Structural debt register

Record only verified, actionable issues that cannot safely be fixed in the current task. Each entry states evidence, impact and a concrete next action; link the relevant path or issue. Close or remove an entry only after the fix and verification. No per-task log or arbitrary debt score is required; report small completed cleanups in the PR or task summary.

| ID | Evidence / debt | Impact | Next action |
| --- | --- | --- | --- |
| SD-001 | [CI requirements](../requirements-ci.txt) pin the upstream validator commit but do not fully lock transitive dependencies | Reproducibility and supply-chain risk across CI | Evaluate a reproducible dependency lock, verify clean install and cache behavior |
| SD-002 | [Roadmap](roadmap.md) records an outstanding standalone installation smoke test | Installation regressions may go undetected | Test canonical Skills CLI installation in an isolated environment; record results |
| SD-003 | [PPT skill](../skills/academic-paper-pptx/SKILL.md) has no committed behavior-evaluation fixtures; current checks are structural and textual | Output or native editability regressions may go undetected | Add representative evidence, equation and rendering regression fixtures when touching PPT behavior |
