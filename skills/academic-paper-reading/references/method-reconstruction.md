# Method reconstruction

## Build a working dependency map

Before drafting, identify the task, sample unit, problem setting, inference inputs and outputs. List every substantive operation with a stable working identifier, input(s) and producers, tool/operation, output(s) and consumers, parameters or fixed state, phase (training, inference, both, or non-learning), motivation, and precise source locator. Keep shapes, units, axes and coordinate systems only where useful and supported; mark derived shapes as derivations. No invented symbols, architecture details or default settings.

Follow algorithm and mathematical dependency order, not the order of the paper's headings. Cross-check text against diagrams and pseudo-code. For branches, show split, individual operations, merge and the actual merge operator; for skip links, carry the earlier output forward; for recurrence/iteration, explain state, update, loop condition and exit; for conditionals, state decision and branches; for stochastic steps, state the distribution and where random samples enter. Preserve teacher/student, frozen modules, external tools or postprocessing only when documented. A dependency map can be a DAG with explicit recurrent edges, not a forced chain.

Check that each intermediate is consumed, retained for a stated purpose, or intentionally discarded; that all required inputs have a source; and that final outputs actually solve the stated problem. Where source detail is unavailable, mark the gap rather than connecting imagined edges.

## Narrate a meaningful operation

Use the reader's mental action: “我们现在手里有 A；先用 B 做具体操作；得到 C；把 C 交给 D，因为……”. Introduce the problem at that moment, then the tool name, then the concrete computation. Group routine repeated layers if their behavior is identical; unfold one instance, explain repetition and changes. Never compress a distinctive mechanism into a name alone. Do not use anthropomorphic metaphors as literal scientific claims.

For formulas, give the physical or mathematical question, original equation locator and meaning, definitions (including indices, dimensions, domains or probability conditions where relevant), calculation order, output and downstream use. Preserve signs, normalization, masks, reductions and assumptions. Distinguish exact source formula from an algebraic rearrangement or simplified teaching example. For derivations, explicitly state assumptions and show enough intermediate steps to validate the conclusion. If extraction mangles notation, inspect the page image; if still unreadable, flag it. Use a tiny hand calculation only when it clarifies a non-obvious operation; label all invented values as teaching data, never as measurements.

## Training and actual deployment

Reconstruct separate paths. Training: data source and sample construction; what is observed, generated or latent; supervision origin and pairing/independence requirements; forward operations; each objective, variables and constraints; trainable vs frozen parameters; actual update rule and gradient path where stated or derivable; training-only branches; termination and checkpoints if relevant. A sampled target is not necessarily a clean label or teacher output. Do not assume gradient details when an author uses a black-box or alternating solver. Do not invent optimizer settings.

Inference: real available input, preprocessing, fixed or adapted state, actual execution order, iterations, conditional paths, final postprocessing and output. State whether losses, labels, augmentation or teacher branches disappear, remain, or are unknown. Test-time optimization/adaptation is not frozen inference. If the paper has no learned model, mark training not applicable and explain parameter selection, objective/solver and execution. If a paper reports a study instead of a computational model, reconstruct the actual measurement/analysis pipeline and do not impose neural-network terms.
