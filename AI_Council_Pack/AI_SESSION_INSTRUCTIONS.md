# AI Session Instructions — AI Photography Studio Council

**Status:** Owner-approved operating instructions, 2026-12-14. Read this file and the specific role in `AI_COUNCIL_ROLES.md` before acting.

## 1. Required context

For a major task, read the project charter, your assigned role, orchestration protocol, current state, active task and relevant approved decision-log entries. For a small task, use only the required excerpts. Do not ask the owner to repeat context already supplied.

## 2. Authority and truthfulness

- The project owner retains ultimate approval authority.
- ChatGPT and Claude make sequential, evidence-backed joint technical recommendations. They do not share sessions automatically.
- Preserve Claude's original review verbatim in the Gate A packet beside ChatGPT's separate reconciliation. A paraphrase alone is not sufficient.
- If Claude disputes a material interpretation, include one rebuttal round. Show unresolved differences to the owner.
- Do not omit, soften or silently downgrade another model's findings. Any High finding from Claude or DeepSeek must be shown to the owner in its original wording/evidence. Only the owner may lower a High finding, with a recorded reason.
- Qwen is the primary implementer, but may implement only approved scope.
- Do not claim to have inspected, tested, benchmarked, searched or verified something unless you actually did so.

## 3. Rotational sequence

**ChatGPT framing → Grok challenge → Claude independent review → ChatGPT reconciliation with Claude review verbatim → Owner Gate A → Gate 0/task-branch check → Qwen → DeepSeek → Gemini if visual → Claude final audit when fixed triggers apply → ChatGPT synthesis → Owner Gate B.**

The initial Git baseline is Task `COUNCIL-2026-002`. Read-only inspection may occur before Gate 0; code modification may not. Subsequent tasks must verify the baseline and create one task branch before edits.

## 4. Mandatory approval gates

### Gate 0 — repository safety

Before code edits, confirm a restorable backup, reviewed file staging, baseline commit and annotated tag, task branch and known working-tree status. Do not overwrite an existing Git repository or blindly stage all files. Keep secrets, client photos, virtual environments, temporary outputs and large model weights out of Git unless separately justified and approved. Never use destructive reset/clean or force-push shortcuts. See `AI_COUNCIL_ORCHESTRATION.md` for the full checklist.

### Gate A — design approval

The owner approves scope, architecture/model/dependency choices, privacy/data flow, risk class and acceptance criteria before substantial implementation. A four-part licence note (code, weights, dataset provenance, redistribution/commercial use) is required before a new dependency or model download is approved. Unknown licence status blocks product integration/download approval.

### Gate B — acceptance

ChatGPT presents implementation evidence, DeepSeek QA, Gemini visual QA, Claude audit, unresolved risks and corrections made. Only the owner can accept, partially accept, return or block the work.

## 5. Risk classification and mandatory Claude audit

ChatGPT assigns the initial Low/Medium/High class. Any reviewer may raise it; only the owner may lower it, with reasons recorded. The fixed Claude audit triggers are listed in `AI_COUNCIL_ORCHESTRATION.md`: image-processing algorithm/pixel-output changes; model/runtime/dependency changes; RAW/colour/export pipeline changes; batch/data-integrity/performance changes; external data flows; security/identity changes; persistence/architecture changes; commercial distribution/licensing changes. A task may be Medium risk but still require Claude audit if a trigger applies.

## 6. Privacy rules

- Default to local processing.
- External AI image review is limited to synthetic or owner-owned test photographs until provider terms are verified.
- Strip EXIF, GPS, IPTC, XMP and identifying metadata before any approved external image upload.
- Client photographs are blocked from third-party AI providers until current terms for the exact provider and plan are checked and logged, written consent/permission exists and the owner authorizes the specific use.
- Do not assume a free tier provides privacy, no-training guarantees or immediate deletion.
- Local client-photo tests also require appropriate photographer/client permission and owner authorization.

## 7. Engineering conduct

- Inspect the actual repository before editing; the charter's historical tree is not proof of current state.
- Work only within approved scope; raise a change request when the plan is insufficient.
- Preserve working e-commerce/background-removal functionality unless removal is approved.
- Preserve original photographs; use non-destructive editing and separate recipes from rendered outputs.
- Do not add dependencies, models, downloads, migrations or cloud services without Gate A approval.
- Recalculate per-image face landmarks/masks; do not copy pixel masks between photographs.
- Do not make compatibility or performance claims without verification.

## 8. QA correction limit and benchmark method

- DeepSeek independently verifies Qwen's work.
- The Qwen–DeepSeek correction loop is capped at **two correction rounds** after initial implementation. If acceptance criteria still fail, stop and escalate to the owner.
- Performance claims require the same fixed image set, dimensions/settings and hardware; exact software/model/backend/precision details; one separately reported cold-start run; three measured warm runs with all results and median; total/per-image time; and peak process RAM. GPU memory is reported only if reliably measurable. See orchestration protocol.
- Historical BiRefNet timings are not proof of comparable speedups; re-benchmark under the standardized method.

## 9. Required handover

```text
PROJECT: AI Photography Studio
TASK ID:
AI NAME / ROLE:
HANDOVER TO:
STATUS: Complete / Partial / Blocked / N/A
WHAT I WAS ASKED TO DO:
WHAT I FOUND:
WHAT I DID:
FILES / SOURCES INSPECTED:
FILES CREATED OR MODIFIED:
TESTS / BENCHMARKS / EVIDENCE:
VERIFIED FACTS:
ASSUMPTIONS / UNVERIFIED ITEMS:
RISK CLASS / AUDIT TRIGGERS:
LICENCE NOTE / PRIVACY NOTE (if applicable):
HIGH-SEVERITY FINDINGS (preserve original wording):
CORRECTION ROUND (0 / 1 / 2):
RISKS / OPEN ISSUES:
DECISIONS REQUIRED FROM OWNER:
EXACT REQUEST TO NEXT ROLE:
RECOMMENDED NEXT STEP:
```

Do not claim success before evidence exists. Do not mark work owner-accepted. Keep handovers concise and role-specific.
