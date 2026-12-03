# Chat output template

Default: readable Chinese in the chat, with original figures where supported. No required file, fixed reading time, word count or number of steps. Use compact headings, numbered operations, natural transitions, and local citations. Adapt subsections to the actual method and user scope. No unnecessary introduction about reading process or repeated generic summaries.

## 一句话读懂
One sentence: problem, real input, core operation and final output. Identify paper/version and scope if needed.

## 为什么要做这件事
Explain the concrete deficiency and the root cause supported by the paper; distinguish your interpretation. Introduce only concepts needed for the following steps.

## 先看原始方法总览图
Display verified original with figure number, caption/title, source/version and page. Point out starting point, arrows, branch/merge and end. If absent/unavailable, state the reason and give locator if known; a labeled supplementary text flow may assist.

## 像人一样一步步手动处理
For each meaningful operation in actual dependency order:

### 步骤 n：用动词描述当前操作
**输入：** what we now have and where it came from.
**使用工具：** exact operation/module/algorithm; define jargon.
**处理过程：** concrete transformations in readable sequence, not just a module name. Explain the original module figure and key formula here, with citations. Optionally a synthetic hand calculation with defined values.
**得到结果：** actual output, meaning and where it goes next.
**为什么这样做：** problem at this step, assumption and mechanism; label author motivation vs analysis.
**原文依据：** local locator(s) if not already adjacent.

At branches, say which output is saved, which paths run independently, how they combine. At loops, show one pass then the recurrence and exit. Transition directly to the next step with the previous result. Keep data and model state distinct.

## 模型究竟如何训练
Data, supervision, forward pass, losses/objective, learned/frozen state and updates. Describe non-neural optimization if applicable; state not applicable when no training exists.

## 实际推理如何运行
Real test input to final output, dependencies and differences from training, including any test-time adaptation. Avoid duplicating the full main method; focus on phase-specific distinctions.

## 实验究竟证明什么
Main results, meaningful ablations, cost and generalization where reported, comparison conditions and limitations of the evidence.

## 创新、假设与局限
Summarize the mechanism-level innovation and its verified evidence. Separate hypotheses, reported limitations, AI inference and unknowns.

## 对研究的启发（有相关性时）
What can transfer, what cannot, why, and how to falsify or evaluate a proposed change. Keep this outside the author's method.

## 最后把完整故事串起来
A concise chain starting with the real input and ending with the final output; preserve branches and loops. Give a few targeted recall prompts (e.g. what does this operation consume and produce, why is it necessary, what changes in inference?) and a compact answer/check path when useful. Report unresolved source/figure gaps here or next to affected steps. Do not claim reader comprehension without testing it.

For a narrowly scoped question, retain the evidence and step structure but focus only on the requested part. For incomplete evidence, state the coverage first, deliver what can actually be supported, and avoid a false full-review label.
