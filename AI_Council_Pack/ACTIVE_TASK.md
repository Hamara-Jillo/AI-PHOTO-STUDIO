# Active Council Task

**Task ID:** COUNCIL-2026-002  
**Title:** Establish verified Git baseline, backup and task-branch workflow  
**Created:** 2026-12-14  
**Owner:** Project owner  
**Assigned implementer:** Qwen  
**Current status:** CLOSED — Gate 0 accepted by the owner on 2026-12-19 after DeepSeek PASS WITH CONDITIONS review and ChatGPT reconciliation. Accepted residual risks are documented in CURRENT_STATE.md and DECISION_LOG.md.
**Governance authority:** DEC-2026-007 and DEC-2026-008

## Problem and user value

The project must have a verified rollback point before any further application-code implementation. The current repository path and Git state have not been inspected in this council task. The Git baseline is therefore not yet confirmed and blocks implementation of the Facial Intelligence POC or other code features.

## Scope

### In scope

1. Locate the actual `product-bg-remover` / AI Photography Studio project directory and confirm it is the correct working copy.
2. Inspect Git status, branch, commit history, remotes, tracked/untracked files and existing ignore rules.
3. Create a restorable backup before changing repository state.
4. Review and update `.gitignore` safely, excluding secrets, private/client photographs, virtual environments, caches, temporary outputs and large model weights unless explicitly approved for versioning.
5. Preserve existing Git history if present. If no Git repository exists, initialize one only after backup and inspection.
6. Review the staging list; create a baseline commit if needed, and an annotated baseline tag.
7. Create a dedicated task branch according to the repository's conventions.
8. Verify commit hash, tag, branch and working-tree status.
9. Produce an auditable report of commands run, backup location, files tracked/excluded, tag and branch.

### Explicitly out of scope

- Any application feature implementation.
- Refactoring or changing runtime code.
- Deleting files, resetting history or cleaning generated files.
- Pushing to a remote, changing remote URLs or publishing the repository.
- Uploading photographs, source code or model assets to external services.
- Committing credentials, client images, virtual environments, caches or model weight binaries without a separate owner decision.

## Safety constraints

- Start with read-only inspection.
- Do not assume a historical path is current; verify it.
- If the repository path is not available to the AI session, stop and request the exact local path or access method.
- If the working tree contains unexplained or user changes, preserve them and ask before staging/committing.
- Do not overwrite/reinitialize an existing Git repository.
- Do not run `git reset --hard`, `git clean -fdx`, force-push or history rewriting.
- Do not push to a remote.
- If secrets or identifiable photographs are discovered in history, do not rewrite history automatically; report the exposure and recommend a separate owner-approved remediation.

## Acceptance criteria

- [ ] Correct project directory is confirmed.
- [ ] Pre-change backup exists and its location/content are reported.
- [ ] Existing Git history is preserved, or Git is initialized only if absent.
- [ ] `.gitignore` safely excludes secrets, virtual environments, temporary outputs, private/client images and large model weights unless approved otherwise.
- [ ] Baseline commit exists or an existing clean commit is identified as the baseline.
- [ ] Annotated baseline tag exists and points to the reported commit.
- [ ] A dedicated task branch exists and is active.
- [ ] Working-tree status is reported; preferably clean, otherwise every remaining change is explained.
- [ ] No remote push or destructive history operation occurred.
- [ ] Qwen provides exact commands, commit hash, tag, branch, backup location and file inclusion/exclusion summary.

## Required council rotation

This is a tightly scoped infrastructure-safety task, already authorized by the owner. Read-only checks and the baseline operation itself are in scope. If a material ambiguity or destructive action is encountered, stop and escalate rather than improvise.

| Order | AI / Role | Status | Handover |
|---|---|---|---|
| 1 | ChatGPT — task definition | Complete | Task and safeguards prepared |
| 2 | Grok — innovation review | N/A | No product decision or feature design |
| 3 | Claude — risk review | Required if repository has existing history, sensitive files or risky state; otherwise focused review of Qwen plan | Pending |
| 4 | ChatGPT — reconciliation | Pending | Preserve Claude's original wording if supplied |
| 5 | Owner — Gate A / task authorization | Approved 2026-12-14 for this defined baseline task | DEC-2026-007/008 |
| 6 | Qwen — repository inspection and baseline | Pending repository access | |
| 7 | DeepSeek — verify Git/ignore/backup report | Pending | |
| 8 | Gemini — visual QA | N/A | No visual artifact |
| 9 | Claude — final audit | Required if audit trigger or High finding arises | Pending / N/A with reason |
| 10 | ChatGPT — final synthesis | Pending | |
| 11 | Owner — Gate B | Pending | |

## Owner approval record

Approved by the project owner on **2026-12-14**: establish the Git baseline and rollback process before any further application-code implementation. This approval does not authorize deleting files, rewriting history, pushing to remotes or including sensitive/large files in Git.

## Gate 0 completion record

Do not fill until actual repository evidence is supplied:

- Repository path:
- Backup path and scope:
- Existing Git state:
- Baseline commit hash:
- Annotated tag:
- Task branch:
- `.gitignore` changes:
- Files tracked/excluded:
- Final `git status`:
- Commands run:
- DeepSeek verification:
- Owner Gate B decision:

## Next task after acceptance

Prepare the Facial Intelligence Proof of Concept task brief. It must undergo the standard council review, include a four-part licence note for any proposed model/dependency/download, and receive a separate Gate A approval before implementation.


---

## Progress update — 2026-12-19

This section supersedes the original "awaiting actual repository inspection/access" status above. It records owner-supplied Windows terminal evidence; the coordinator has not independently accessed the Windows filesystem.

### Completed / evidenced

- Correct Windows project directory was identified and used for Git and asset inventory commands.
- Local Git branch reconciliation was reported complete: local `main`, `origin/main` and `council/2026-002-git-baseline` at `3224a0df23b4192faa12200026eb757954806a29`.
- Annotated tag `baseline-20261216` points to `9bd62a35f0d60733afb61bf9991474a2e06aec5e`.
- Existing Git bundle was verified; SHA-256: `BB5A2EB28256C8ADA92AC6C23C565BAE40AB59764FF51BCA9AE54124CF817E6D`.
- Local `.gitignore` correction was verified with `git check-ignore`; it remains a local modification in the last reported status.
- USB destination inspection established that D: and E: belong to the same healthy physical USB drive. D: is the NTFS VENTOY partition with 7.68 GiB free; E: is the small EFI partition and must not be used.
- D: contains existing personal files/projects. The proposed backup folder does not exist.
- Project inventory: 49,835 files, 5.28 GiB. Estimated free space after a complete copy: 2.39 GiB.

### Still pending — do not mark Gate 0 complete

- External USB copy has **not** been evidenced as run. No Robocopy exit code or summary is available.
- External copy has not been verified by file count, byte count and SHA-256 comparison.
- Final local Git working-tree/staging review remains outstanding. Last reported status: modified `.gitignore`, untracked `backup/`.
- DeepSeek independent verification is pending.
- Owner Gate B acceptance is pending.

### Next action

Run the approved non-destructive Robocopy operation into a dated folder under `D:\AI-PHOTO-STUDIO-BACKUP\product-bg-remover-20261219`. Preserve all existing USB contents. Do not use `/MIR`, `/PURGE`, formatting, deletion or cleanup commands. After copying, inspect the Robocopy exit code and summary, then perform SHA-256 verification. If the copy fails or the drive runs out of space, stop and report the exact result; do not delete existing USB files to make room.

No remote push, application-source edit, dependency change, model download or feature implementation is authorized by this progress update.


---

## Latest Gate 0 evidence update — 2026-12-19

**This is the latest authoritative task snapshot and supersedes earlier progress/status statements above wherever they conflict.** Evidence was supplied by the owner from the actual Windows PowerShell session; the coordinator has not independently accessed the local Windows filesystem.

### Local baseline — verified from supplied terminal output

- Repository path: `C:\Users\Administrator\OneDrive\Documents\Hubby's Stuff\Projects\product-bg-remover`.
- Active branch: `council/2026-002-git-baseline`.
- Baseline commit: `7dc9edcaf4ca584c2b76fca73fb681de74582ad3` — `Establish verified Git safety baseline`.
- Commit contains only the `.gitignore` change.
- Annotated tag: `baseline-20261219`; its peeled target equals the baseline commit.
- Existing `baseline-20261216` tag remains intact.
- Final worktree status: clean; `git status --short --branch` printed only `## council/2026-002-git-baseline`.
- Local `main` remains at `3eb162c64b28b901b981c1b076b533d618c1b830` tracking `origin/main` from the last local branch verification. The task branch commit has not been pushed.

### Ignore rules and staging review

- The malformed PowerShell wrapper lines in `.gitignore` were corrected.
- `.env` is ignored; `.env.example` is explicitly allowed.
- Virtual environments, caches, generated input/output/temp/log assets, model assets, quality reports and `backup/` are ignored.
- The baseline commit's only changed path is `.gitignore`.
- Earlier tracked-path pattern checks found no paths matching the inspected sensitive-file or image/model extension patterns. These checks are not a comprehensive content-based secret scan and must not be represented as one.

### Recovery bundle — verified

- Path: `backup\baseline-20261219\repo.bundle`.
- Size: 153,981 bytes.
- SHA-256: `EAD126457BEA5B6F5031BFF14C9595FB38FECADB9782EF20BD498F9D59DEFA59`.
- `git bundle verify` succeeded and explicitly reported complete history.
- Included refs: task branch at `7dc9edc`, local `main` at `3eb162c`, and both annotated baseline tags.

### Existing external backup — previously verified

- Full project copy: `D:\AI-PHOTO-STUDIO-BACKUP\product-bg-remover-20261219`.
- Previous verification covered 49,835 source files (5.28 GiB), with zero missing files and zero SHA-256 mismatches.
- The owner explicitly directed that USB checks not be repeated. Treat this as previously supplied verification evidence; do not claim a fresh re-verification.

### Acceptance criteria status

- [x] Correct project directory identified and used.
- [x] Pre-change full project backup exists; location and scope reported; 49,835 files previously hash-verified with zero missing/mismatches.
- [x] Existing Git history preserved.
- [x] `.gitignore` corrected and reviewed; note that filename-pattern checks are not a comprehensive secret scan.
- [x] Baseline commit created and identified.
- [x] Annotated baseline tag exists and resolves to the baseline commit.
- [x] Dedicated task branch exists and is active.
- [x] Working tree clean.
- [x] Fresh Git bundle contains both branches and both baseline tags; complete history and SHA-256 recorded.
- [x] No destructive history operation or application-source change was reported.
- [x] DeepSeek independent verification received and reconciled.
- [x] Owner Gate B acceptance recorded.

### Remote documentation update

The owner explicitly authorized updating `CURRENT_STATE.md` and `ACTIVE_TASK.md` on GitHub. This authorization applies to these council progress documents only; it does not authorize pushing the local task branch or application source. The documentation-only remote commits will make the local checkout's `main` stale until it is later fetched/fast-forwarded. Do not overwrite or force-update refs.

### Current disposition and next action

**Gate 0 is NOT CLOSED.** Technical baseline and recovery evidence are complete based on supplied outputs; independent DeepSeek review and explicit owner acceptance remain mandatory.

1. Send DeepSeek the independent verification brief and all relevant evidence.
2. Preserve DeepSeek's complete original response.
3. ChatGPT reconciles the findings, retaining unresolved/high-severity findings without silently downgrading them.
4. Present the consolidated result to the owner for explicit Gate B acceptance.

No application implementation, dependency installation, model download, source change, or local task-branch push is authorized. After Gate 0 acceptance, COUNCIL-2026-005 may begin as a read-only baseline assessment; implementation still requires separate Gate A approval.


---

## Gate 0 closure — owner acceptance — 2026-12-19

**Task status: CLOSED.** The owner explicitly accepted Gate 0 after reviewing DeepSeek's **PASS WITH CONDITIONS** verdict and ChatGPT's reconciliation.

### DeepSeek findings and disposition

- **Medium — no verified offsite backup:** accepted residual risk. The existing USB backup remains accepted based on prior hash verification; no repeat USB checks are required.
- **Low — no comprehensive content-based secret scan:** accepted limitation. Filename-pattern checks/manual review are not represented as a comprehensive secret scan.
- **Low — no test restore:** accepted verification gap. `git bundle verify` passed and confirmed complete history, but no test clone has been performed.
- **Informational — USB evidence:** accepted as previously supplied; no re-verification was requested.
- **Tag-target assumption:** resolved by supplied evidence showing `baseline-20261219^{}` equals the baseline commit and the commit changes only `.gitignore`.

### Gate 0 acceptance

- [x] DeepSeek independent review received and reconciled.
- [x] Owner explicitly accepted Gate 0 on 2026-12-19.
- [x] Gate 0 closed with residual risks recorded.

### Next authorized task

Proceed to **COUNCIL-2026-005 — Facial Intelligence POC baseline assessment**, read-only only, using the actual Windows checkout. No code edits, package installation, model downloads or implementation are authorized. A separate owner-approved Gate A is mandatory before implementation or new dependency/model acquisition.

The GitHub documentation-only updates on remote `main` mean the local checkout must be safely fetched/fast-forwarded before further local Git work. Do not push the task branch or application source under this authorization.
