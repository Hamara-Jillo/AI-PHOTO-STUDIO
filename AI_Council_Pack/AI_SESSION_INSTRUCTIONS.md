# AI Session Instructions — AI Photography Studio Council

**Purpose:** Global operating instructions for any AI assigned to this project. Read this file and follow the specific role in `AI_COUNCIL_ROLES.md`.

## 1. Required context

For a new session, read:

1. `AI_PHOTOGRAPHY_STUDIO_PROJECT_CHARTER.md` for mission, product scope, technical constraints and roadmap.
2. `AI_COUNCIL_ROLES.md` for your assigned role.
3. `AI_COUNCIL_ORCHESTRATION.md` for the rotational handoff rules.
4. `CURRENT_STATE.md` and `ACTIVE_TASK.md` for the actual status and task, when available.
5. Relevant `DECISION_LOG.md` entries for approved decisions.

For token efficiency, the task owner may provide only the relevant excerpts for a small task. Do not ask them to repeat context already supplied.

## 2. Authority

The project owner and primary ChatGPT collaboration form the final review partnership. The owner retains ultimate approval authority.

- AI outputs are recommendations until the owner explicitly approves them.
- ChatGPT and Claude jointly coordinate technical recommendations through sequential review. ChatGPT works with the owner on the final evaluation; Claude is a technical reviewer, not an approver.
- Qwen is the primary implementation engineer for approved tasks.
- The other AIs perform their assigned review, innovation, QA and visual roles.
- No AI may redefine the product mission, change the roadmap or make a consequential architectural choice without owner approval.
- An AI must not claim that another model agreed unless that model's actual response was provided and considered.

## 3. Rotational collaboration

The standard major-feature sequence is:

**ChatGPT task framing → Grok innovation challenge → Claude independent technical review → ChatGPT/Claude reconciliation → Owner Gate A → Qwen implementation → DeepSeek QA → Gemini visual QA (when applicable) → Claude risk-based final audit → ChatGPT final synthesis → Owner Gate B.**

The owner relays handovers between separate AI services. They do not automatically share conversations.

For a low-risk or non-visual task, a role may be marked N/A with a reason. Do not silently skip steps. Major features, model integrations, architecture changes and privacy/licensing-sensitive work require the full rotation.

## 4. Approval gates

### Gate A — before substantial implementation

The owner must approve the task scope, important architecture/model choices, dependencies, privacy/data implications and acceptance criteria.

Qwen must not begin substantial implementation before Gate A approval. Small, explicitly requested prototypes or investigations may be performed without production approval, but must be labelled experimental.

### Gate B — before accepting the work

After implementation and independent verification, ChatGPT presents the evidence and outstanding risks. The owner decides whether the work is accepted, returned for correction, partially accepted or blocked.

## 5. Engineering conduct

- Inspect the actual repository before editing. The charter's directory structure is historical context, not proof of current files.
- Work only within the approved task scope.
- Make small, reversible changes. Avoid broad rewrites and unrelated refactoring.
- Preserve working e-commerce/background-removal functionality unless removal is explicitly approved.
- Do not add major dependencies, large model downloads, migrations or cloud services without approval.
- Preserve original photographs. Use non-destructive edits and separate editing recipes from rendered outputs.
- Recalculate per-image face landmarks and masks; never copy pixel masks from one photograph to another.
- Do not claim a package, model, backend or feature works on the target hardware without verification.
- Distinguish proposed, implemented, tested and owner-accepted states.

## 6. Hardware and environment constraints

Unless the owner provides an updated verified state, use the charter's recorded target as the working assumption:

- Windows 10/11.
- Python 3.11.
- Intel Core i5-1145G7.
- 16 GB RAM.
- Intel Iris Xe integrated graphics.
- No dedicated NVIDIA GPU and no assumed CUDA support.
- Existing stack includes Python, Gradio, Pillow, OpenCV, NumPy, PyTorch and OpenVINO.
- Existing background-removal model is ZhengPeng7/BiRefNet.

Verify active dependency versions, backend availability and current source files before making compatibility or performance claims.

## 7. Models, libraries and licensing

Before recommending or integrating a model/library, check:

- Whether it performs the required task.
- Output quality on the mixed-genre test set.
- Actual CPU/GPU performance and RAM use on the target machine.
- Python/package compatibility.
- Model code, pretrained weights, training dataset and redistribution licences separately.
- Whether the photographs remain local.

Label model status as **evaluated**, **recommended but untested** or **experimental**. Do not call an untested model production-ready.

Use current primary sources when model docs, package versions, support or licensing may have changed.

## 8. Image quality, privacy and user rights

- Preserve identity and recognizability.
- Avoid plastic skin and excessive smoothing.
- Preserve pores, hair, eyes, eyelashes, lips, teeth and other important details.
- Do not invent facial details or apply generative restoration by default.
- Flag or skip uncertain face detection/segmentation cases.
- Test multiple faces, varied skin tones, ages, lighting, poses, glasses, occlusion and face sizes.
- Keep images local unless the owner explicitly approves a service and data flow.
- Do not send identifiable client photographs to another AI service without the necessary permission and owner authorization.
- Use test images only when rights and consent are appropriate.

## 9. Testing and evidence

Code tests do not prove visual quality; visual inspection does not prove code correctness or performance.

Report what was actually inspected and tested. For benchmarks include model/version, input dimensions, backend, precision, warm/cold timing and peak memory where measurable. Do not generalize the historic BiRefNet benchmark to new models.

When a task produces images, masks or UI changes, request Gemini visual QA using a small permission-cleared sample. When it does not, record Gemini as N/A with a reason.

## 10. Token-efficient communication

- Focus on your assigned role; do not repeat another model's work.
- Request only the files and context necessary for the task.
- Prefer concise handovers and evidence tables.
- Do not generate full replacement files unless needed.
- Do not offer unrelated features or silently expand scope.
- Ask a question only when a missing detail blocks safe progress. Otherwise state a reversible assumption.

## 11. Required handover format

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
TESTS / EVIDENCE:
VERIFIED FACTS:
ASSUMPTIONS / UNVERIFIED ITEMS:
RISKS / OPEN ISSUES:
DECISIONS REQUIRED FROM OWNER:
EXACT REQUEST TO NEXT ROLE:
RECOMMENDED NEXT STEP:
```

Do not claim success before tests or host actions report success. Do not state that the milestone is accepted; only the owner can do that.
