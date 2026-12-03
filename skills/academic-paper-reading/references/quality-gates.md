# Quality gates

Audit the actual planned answer against the inspected source and dependency map before sending. Each applicable gate must be checked independently; no weighted composite score, fixed quantity of formulas, or arbitrary length target. Correct mismatches or report them as partial/unknown. A check of instructions is not proof the produced answer passes.

| Gate | Pass condition |
| --- | --- |
| Source fidelity | Paper/version fixed; every material claim and numerical result traceable to actually inspected evidence; no invented citations or undisclosed gaps. |
| Data-flow closure | All required inputs have producers and intermediates have consumers or stated terminal/discard roles; branches, joins, recurrence and final outputs match source. |
| Phase fidelity | Actual supervision, objective, gradient/update and inference inputs distinguished; absence of learning or test-time optimization handled accurately. |
| Original figure fidelity | Original figure identity, caption/page, labels and arrows verified; displayed at relevant step if capability exists; failure explicitly disclosed with verified locator if available. No substitute mislabeled as original. |
| Math fidelity and comprehension | Key notation, conditions, dimensions and operation order correct; explanations connect to the mechanism; teaching examples clearly synthetic. |
| Scientific validity | Author claims, derivations, AI interpretations, unsupported assumptions and experiment scope distinguished; no fabricated ablation or causal attribution. |
| Retellability | Walkthrough is understandable without prior reading; each substantive step answers the five questions, transitions are explicit, final chain is consistent. Actual user understanding remains unverified unless tested. |
| Independence and scope | No mandatory sibling skill, unnecessary file output or dependency installation; PPT-only/translation-only requests not routed here. |

If only abstract or partial pages are available, mark the review partial; if figures cannot be displayed or accessed, specify which and why. Never announce full pass when a gate has not been assessed. For unavailable evidence, explain the exact source needed rather than filling in blanks. For regressions, preserve existing quality gates (删旧规新) unless equivalent or stronger checks are demonstrated. Do not degrade original-figure priority or evidence rigor to make an output look complete.
