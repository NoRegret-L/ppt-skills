# Scientific analysis

## Explain experiments after the method

Map each central claim to the problem root cause, author-stated hypothesis or mathematically justified assumption, implemented mechanism, and actual test. Identify novelty relative to baselines actually discussed. Distinguish mechanism innovation, engineering choices and prior art; do not infer novelty merely from a new name. Avoid attributing a root cause or theoretical claim to authors when only the assistant infers it.

For main experiments identify datasets/splits, task, metric and direction, protocol, baselines, exact values and source locations when available. Interpret comparable settings only; distinguish absolute change from relative change, percentages from percentage points, and accuracy from efficiency. Report uncertainty, seeds or error bars only if present; absence of reported variance is not proof of insignificance. Cost claims need reported hardware/settings or a labeled theoretical complexity analysis.

For each relevant ablation state what changes, what remains controlled, metric, actual observed direction/value and evidence locator. Explain what it supports and confounders or missing controls; an ablation does not by itself prove the causal story. If no direct experiment isolates a module, say so instead of assigning a gain to it. Do not invent missing comparisons, performance or limitations. Separate author-reported limitations from plausible but untested failure conditions. Include the strongest counterevidence or trade-off relevant to the paper.

## Optional research transfer (only when relevant)

Separate this section from the paper explanation. Use known user research context or explicit task; do not invent it. For each candidate, articulate:
- problem root cause in the user's setting and why it resembles (or differs from) the original;
- transferable inductive bias/assumption (geometric, statistical, symmetry, variational or information-theoretic where appropriate);
- how the mechanism works and its input/output compatibility;
- benefits and risks (performance, efficiency, data semantics, functionality, compatibility, experience, security; local or global scope as relevant);
- a discriminating ablation/control and expected failure condition.

Preserve original design choices and empirical hyperparameters in the explanation even when theoretically weak. For a new design, first search mature implementations if tools permit; do not copy a method without its assumptions. Prefer a derived constraint, adaptive estimate or justified prior over arbitrary loss weights, thresholds and branch coefficients. If a constant is necessary, justify how it is determined and test sensitivity; do not relabel an arbitrary constant as a theory. Explicitly label proposed mechanisms as AI proposals, not paper contributions. Avoid speculative claims of improvements without experiments.
