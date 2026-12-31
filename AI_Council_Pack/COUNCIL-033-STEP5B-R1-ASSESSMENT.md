# COUNCIL-033 Step 5B — R1 Source-Specific Assessment Record

**Recorded:** 2026-12-31  
**Assessment author:** Claude (independent technical auditor; report supplied by project owner)  
**Finding:** R1 — incomplete inventory may be reported as complete  
**Technical verdict:** **FAIL**  
**Council disposition:** OPEN — technically demonstrated; NOT OWNER ACCEPTED  
**Severity:** Medium (Claude's assessment)

## 1. Executive finding

Claude's source-specific assessment reproduced false-complete inventory results against the supplied Step 5B implementation on Linux. The implementation can return `complete` while files present on disk are absent from the generated manifest.

The principal defect is broader than inode reuse: the inventory performs a single directory enumeration and identity check, then does not verify the directory contents again after file hashing. Additions or directory rebuilds occurring after the initial listing can therefore be omitted without changing the completion result.

This assessment is technical evidence only. It is not owner acceptance of Step 5B, does not close R1, and does not authorize implementation or Step 5C.

## 2. Evidence and provenance

| Artifact | SHA-256 |
|---|---|
| `COUNCIL-033-STEP5B-SOURCE-AND-TESTS.zip` | `d80b124dee40445a478ca35dac7e18e402603c7f6f2ea9820da50bc28c0ad992` |
| `COUNCIL-033-PRE-STEP5B-BASELINE.zip` | `afd60110317b9c132bd2d780f89f904afc42d0aa8782df6f1ce668175304711d` |

Claude reports that both ZIP archives passed integrity checks and every entry in their `SHA256SUMS.txt` manifests matched.

Provenance limitation: the baseline ZIP comment names commit `1b5610a9…`, but that embedded comment is not independent proof of origin. The baseline archive does not contain the three Step 5B files (`dataset_inventory.py`, `dataset_manifest.py`, and `test_face_analysis_dataset.py`); Claude reconstructed their pre-Step-5B versions by reversing `step5b_changes.diff`. That patch applied cleanly and the resulting line counts matched the reported change counts, but the reconstructed versions rely on the diff. Differences in `input_validation.py` and `test_face_analysis_foundation.py` are consistent with recorded pre-existing working-tree modifications. `benchmark_openvino.py` was absent from the Step 5B evidence archive and was not assessed.

Claude also authored the earlier synthetic Linux findings; those experiments are therefore not independent corroboration of the source-specific report.

## 3. Implementation path and mechanism

Claude traced the relevant path:

- `main` (reported line 854)
- `build_inventory` (373)
- `os.walk` loop (429)
- `_open_inventory_file` (231)
- `_validate_and_hash_open_file` (295)
- completion status (649–658)

The report states that `os.walk` lists a directory before the loop body performs `lstat` and compares `(st_dev, st_ino)`. Child identity is obtained through an `lstat` in the parent's iteration. No directory is held open, directory timestamps are not compared, and directories are not listed a second time after hashing.

Step 5B added root/child identity checks and a skipped-directory check. Claude considers these an improvement over the baseline, but insufficient to guarantee that the inventory has not missed later additions or accepted a changed tree.

## 4. Reproduction evidence

Environment reported by Claude: Linux 6.18.44, Python 3.12.3, Pillow 13.0.0, ext4 `/tmp` and tmpfs `/dev/shm`. Tests used synthetic images and scratch copies only.

Reported race probes:

- Rebuilding a directory with its old names plus one additional file after its listing: false-complete in 200/200 ext4 trials; detected in 200/200 tmpfs trials.
- Rebuilding during hashing: false-complete in 200/200 trials on both ext4 and tmpfs.
- Adding a file after listing or during hashing: completion remained true while the file was missing from the manifest, on both filesystems.
- Adding a subdirectory during hashing: completion remained true while its file was missing from the manifest, on both filesystems.
- An unforced second-process addition during a 601-file run: 20/20 runs omitted the file and still returned complete.
- A CLI run printed `Inventory complete`, exited 0, and produced one record while two images were present on disk.

Claude classified inode reuse, post-listing additions, rebuild during scan, and the distinction between identity stability and enumeration completeness as demonstrated. Windows behaviour was not run; equivalent omissions were classified as plausible, while NTFS file-ID reuse remains insufficiently evidenced.

### Supplied test suite

Claude reports the Linux command:

```bash
python3 -B -m unittest tests.test_face_analysis_dataset tests.test_face_analysis_foundation
```

Result: 117 run, 1 failure, 5 skipped. The failure was `test_open_inventory_file_post_open_lstat_identity_recheck` (test line 1781). Claude attributes it to a Python 3.12 portability issue: `Path.is_symlink` performs an additional `lstat`, causing the test's call-count trigger to fire at an earlier check. Claude states this is a test portability fault, not the R1 defect; the post-open check was not exercised by that test on this platform.

The supplied Windows transcripts were not independently reproduced. No Windows execution is claimed.

## 5. Impact and completion semantics

Claude assessed severity as **Medium**. A manifest can silently under-report a dataset, which can affect audits and rights reviews that rely on the manifest. The reproduced defect requires the input tree to change during the run, for example through a concurrent copy or editor export. Claude found no path from this defect to reading outside the approved root or disclosing data.

The current `complete` status is not defensible if interpreted as “every file in the directory is listed.” Based on the observed behaviour, it means only that no problem was detected in the single pass. The existing docstring caveat does not adequately constrain the status, report or console message.

## 6. Correction candidate — not authorized or implemented

Claude proposes a second verification pass after hashing:

1. Record each file and directory's relative path, type and relevant metadata during the initial pass.
2. Walk the tree again after the last hash.
3. Mark the inventory incomplete if any path, type, device, inode, size or timestamp differs.

Claude's revised recommendation replaces the earlier held-descriptor-plus-timestamps proposal. A second pass compares names as well as metadata and addresses the gap between the initial walk and completion of hashing.

This still cannot provide an atomic filesystem snapshot. Changes after verification, or changes that occur and are undone between observations, may be missed. The completion meaning should therefore be explicitly limited to “no change detected; tree assumed quiet.”

Potential acceptance tests identified by Claude include every reproduced false-complete scenario, stubbed identical inodes, nested directories, and an unchanged tree that remains complete. The verification pass itself should also be tested against concurrent changes and enumeration/metadata errors; it must not silently convert an uncertain verification into complete status.

**No correction has been implemented or tested.** The above is a candidate design, not an approved implementation specification.

## 7. Current disposition and authorization boundary

- R1: **OPEN — TECHNICALLY DEMONSTRATED — MEDIUM**.
- Step 5B overall: **NOT OWNER ACCEPTED**.
- Step 5B.1 R2/R3 acceptance remains limited to that correction scope and is not changed by this report.
- The source-specific report does not authorize Step 5C, another correction cycle, source changes, staging, commit, push, merge, rebase, or publication.
- No real-photo inventory, private-data processing, model inference/training, or storage remediation is authorized by this record.
- The project owner retains final decision authority.

## 8. Auditor limitations

Claude did not run Windows tests, did not execute the pre-Step-5B implementation, and did not test deeper nesting, symlink swaps during a run, network/sync filesystems, or unforced rebuilds. The baseline provenance and reconstructed pre-Step-5B files have the limitations described above. No supplied archive or repository was modified during the assessment.
