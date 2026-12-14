# Active Council Task

**Task ID:** COUNCIL-2026-002  
**Title:** Establish verified Git baseline, backup and task-branch workflow  
**Created:** 2026-12-14  
**Owner:** Project owner  
**Assigned implementer:** Qwen  
**Current status:** APPROVED TASK — awaiting actual repository inspection/access  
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
