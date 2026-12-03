# Reading skill evaluation

V1.1 lightweight implementation preview. This directory is repository-only and not required at runtime.

## Reproduce behavioral evaluation

Use cases.json and fixtures/. For each case, run a fresh agent session with only the reading skill available (no sibling skill). For baseline use the user's original manual-walkthrough prompt, without the skill, for positive cases; for routing use the same ordinary request with and without the skill available. Keep model/version, settings, source version, accessible tools and prompt constant. Save actual answer, figure display evidence, routing decision and raw per-check PASS/FAIL/NOT ASSESSED, with justification and source locator. Use an independent reviewer when possible; do not collapse the checks into an aggregate weighted score. Record source-access failures separately. Compare each positive case and negative route, inspect all applicable quality gates from the skill, and repeat after any rule replacement.

Baseline prompt (user-approved requirements, condensed only for this fixture; keep unchanged across runs): 精读论文，像人一样一步步手动处理。先一句话说明问题、输入、输出；每步讲输入、使用工具、处理过程、得到结果、为什么这样做，串起真实流程。训练单独说明数据、监督、损失、更新及与推理区别，不假设论文没写的配对数据或教师。最后给流程链、创新、假设和局限。自然中文，关键公式解释变量，优先展示原图和图题图号，无法展示说明，表格/自绘图只辅助。区分原文和推论，方法先于实验，有关研究时讨论迁移边界。

For full release, additionally run an isolated canonical Skills CLI installation and load the installed root without the PPT skill. Verify original figure display in the intended chat client, not just page extraction. User retellability can be evaluated with a blind recall task; do not assume it from a polished answer.

## Initial source spot checks (2026-12-03)

The implementing assistant inspected original PDF page renders for Transformer Fig. 1/2 and Eq. (1), U-Net Fig. 1, DDPM Fig. 2 and Algorithms 1/2, and Noise2Noise Eq. (6). These are source-grounded fixture anchors, not actual outputs from installed skill runs. Canny PDF could not be opened. Synthetic cases exercise missing evidence and malicious document text. No independent model-trigger runs, baseline comparisons, full-paper answers, client figure-display tests, isolated CLI installation or comprehension study were executed in this environment. All such behavioral checks remain NOT ASSESSED. Do not promote to verified stable status until the original acceptance criteria are met.

## Fast validation

The repository already validates architecture, catalog and all skill frontmatter in its existing fast CI. No new mandatory dependencies, workflow jobs, or model calls are needed. Validate relative references and JSON fixtures when changing them. Behavioral evaluation is deliberately separate from fast CI.

## V1.1 compression regression

Compare the self-contained V1.1 skill against V1.0 at commit `2dfe37c9f8b6c2b2eb0f8652a1d4c890f0262b5a` with the same model, tools and sources, using all existing cases and the original baseline. Review the prior detailed gates (historical `references/quality-gates.md`) and the new inline gates independently: source provenance, data-flow closure, phase fidelity, original-figure fidelity, math fidelity, scientific validity, retellability, independence and scope. Record raw outcomes and actual runtime token counts if the client exposes them; character/byte reductions alone do not prove token savings or behavioral equivalence. Verify no runtime reference reads are required. Static consolidation is not a substitute for these tests.
