# Repository maintenance rules

- Follow the [development guide](docs/skill-development.md). Preserve public skill names, paths, and documented output behavior unless a migration is explicitly approved.
- Every published skill must have its own valid SKILL.md and usable local resources. Keep drafts in docs/proposals, not in the discoverable skills tree.
- Keep skills independently usable; optional handoffs must preserve evidence provenance. Do not invent claims, citations, results, or mathematical derivations.
- Preserve PPT quality gates (删旧规新). Do not claim support for unverified conversion, native equation insertion, or deck editing.
- Before implementing new functionality, inspect mature upstream projects and explain the mechanism, expected benefit, compatibility/security risks, and test strategy. Avoid speculative abstractions and arbitrary weighted scores.
- Run the relevant fast checks and report unexecuted integration or behavior evaluations. Do not weaken a gate merely to make CI pass.
