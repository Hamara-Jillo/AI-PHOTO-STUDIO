# AI Council Governance Review Register

**Review source:** Six findings supplied by the project owner from Claude's review on 2026-12-14. This register records the findings as relayed by the owner; it is not a claim that this document contains Claude's full original artifact or complete review.
**Owner decision:** All six findings approved with ChatGPT's refinements on 2026-12-14.

| # | Finding | Severity as supplied | Approved control | Decision | Status |
|---|---|---|---|---|---|
| 1 | The joint ChatGPT–Claude recommendation could become ChatGPT paraphrasing Claude without Claude seeing the reconciliation. | High | Preserve Claude's complete original review verbatim beside ChatGPT's separate reconciliation in Gate A. Include one rebuttal round if Claude disputes a material interpretation. High findings from Claude or DeepSeek remain visible in original wording/evidence; only the owner may downgrade, with reasons recorded. | DEC-2026-006 | Approved |
| 2 | Client-photo privacy lacked an operational rule; free-tier provider terms were unverified. | Low (lowered from High in supplied table) | Use synthetic or owner-owned samples for external AI review; strip EXIF, GPS, IPTC, XMP and identifying metadata. Client photos are blocked from third-party AI until exact provider/plan terms are checked and logged, written consent/permission exists and owner authorizes the specific use. | DEC-2026-006 | Approved |
| 3 | Audit triggers were ambiguous for image-processing functions/algorithms. | Medium | Separate risk class from fixed mandatory Claude-audit triggers. ChatGPT assigns initial risk; any reviewer may raise; only owner may lower. Any listed trigger requires the audit even if risk is Medium. | DEC-2026-005 | Approved |
| 4 | Licensing was checked too late in the release process. | Medium | Require four-part pre-Gate-A licence note: code, weights, dataset provenance/licence, redistribution and commercial use. Unknown status blocks approval. | DEC-2026-007 | Approved |
| 5 | No Git rollback baseline was established; this blocks implementation. | High | Gate 0 requires repository inspection, backup, reviewed staging, baseline commit and annotated tag, plus one task branch per assignment. Task COUNCIL-2026-002 is the immediate prerequisite. | DEC-2026-007 | Approved; execution pending |
| 6 | QA correction loop had no cap and benchmark protocol was not standardized. | Low | Maximum two Qwen–DeepSeek correction rounds, then owner escalation. Performance claims require fixed dataset/settings, one separately reported cold-start run, three measured warm runs and median, exact environment details and peak RAM. | DEC-2026-007 | Approved |

## Implementation mapping

- `AI_COUNCIL_ORCHESTRATION.md`: five gates, risk classes, audit triggers, privacy and licensing controls, correction cap and benchmark protocol.
- `AI_SESSION_INSTRUCTIONS.md`: concise binding rules for every AI session.
- `AI_COUNCIL_PROMPTS.md`: review, licence, implementation, QA and final-audit prompts.
- `AI_COUNCIL_LOG_TEMPLATES.md`: fields to capture review originals, severity, Gate 0, licence and privacy evidence, correction rounds and benchmark details.
- `DECISION_LOG.md`: owner-approved decisions DEC-2026-005 through DEC-2026-008.
- `ACTIVE_TASK.md`: COUNCIL-2026-002 Git baseline task.
- `CURRENT_STATE.md`: records that the baseline is not yet evidenced and product implementation is blocked.

## Open execution item

The governance decisions are approved. The Git backup/baseline has **not** been performed or independently verified in this documentation update. Qwen must inspect the actual repository in the user's coding environment and complete Task COUNCIL-2026-002. No document should claim Git is already initialized or clean until command output verifies it.
