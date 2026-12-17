# Sprint 0 repository baseline — FND-006

- **Status:** PASSED (FND-006 acceptance: exact remote reference branch and commit captured).
- **Observed date:** 2026-12-17 (UTC).
- **Repository:** `Quique64-API/Fusion360-CAM-Automation` (the original `Quique64-API/API_test` resolves to this renamed repository).
- **Default/reference branch:** `main`.
- **Exact pre-installation commit:** [`977c7772916f8637c5840a371dcc761df7bb56dd`](https://github.com/Quique64-API/Fusion360-CAM-Automation/commit/977c7772916f8637c5840a371dcc761df7bb56dd)
- **Root tree:** `4300e7cd59fdd1efebbb69502889ecfbaa86b092`
- **Parent:** `3af7776a563ac3122018ce39dc2f22ef735e6109`
- **Commit subject:** Update README.md
- **Commit timestamp:** 2026-12-17T02:12:01Z
- **Source:** GitHub connected repository metadata, branch refs, commit metadata and complete recursive tree. No local checked-out Git branch was observed; these values are the remote branch and revision.
- **Initialization archive:** `Fusion_360_CAM_Initialization_Pack_v0.3.0.zip`
- **Archive SHA-256:** `3d13685cd939114a0b5c04b2cd7c430e6f7bf2068ec0c0f968fbd24b95a994b9`

## Pre-installation tracked paths

| Path | Git blob SHA-1 | Mode | Bytes |
|---|---|---|---:|
| `FinalCode_test_1` | `1bf0dda60fb8f97c1a7915dba310f8d3c64c0292` | `100644` | 47562 |
| `Geometry` | `31c225dbe6e8523af76a1e5aa5fbdd241a85cf6f` | `100644` | 2769 |
| `README.md` | `4c773005ac410703bf2d59836b139931978cae71` | `100644` | 28 |
| `Set_Up` | `7d39f2c11f43c9a0224825f4bf6cc6e4d1bedf52` | `100644` | 6040 |
| `ToolPaths` | `96a4b744e3069fbaeb5148ac131df4104c8ada47` | `100644` | 45672 |
| `Tools` | `3227b969a7667b37be57ce19aeaecdc73e5c7673` | `100644` | 2868 |
| `Turning_Operations` | `8480bb8f2ab13d02f3a1650f903cb8f7674117aa` | `100644` | 5416 |

The complete original tree has seven tracked files (the six legacy modules and README). The pack contains 44 files and none collide with tracked paths. The recursive GitHub tree response was not truncated. Existing files are not to be deleted, renamed, modified, or moved. This is baseline identity evidence, not a review or migration approval under FND-007.

## Observed branch refs

| Branch | Commit |
|---|---|
| `4le2me-codex/fix-attributeerror-in-milling-section` | `ed1a75699670c5e374b5573311b931641676e3fc` |
| `Tests` | `b6cf3e729e976c36a44b12de4a1eb27c84973dba` |
| `codex/fix-attributeerror-in-milling-section` | `638ac50f5a0bf588b0b029482abb707d8ecbc697` |
| `ggsblo-codex/fix-attributeerror-in-milling-section` | `fac77ed35070d9b181e9a36c57f18e5ee70c2f9e` |
| `m5p8km-codex/fix-attributeerror-in-milling-section` | `83b96cf55aa1ad17662729c2acf506ca91100a11` |
| `main` | `977c7772916f8637c5840a371dcc761df7bb56dd` |

No existing remote branch contained initialization-pack files when checked. The pack was supplied in the project workspace, rather than observed in the repository.

## Installation preflight (FND-001)

- PASSED: verified all 43 manifest-listed entries by byte size and SHA-256 (44 archive files including manifest).
- PASSED: no collisions with any of the seven tracked original paths on the reference branch.
- PASSED: `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_contract_examples.py` (4 schemas and examples plus cross-contract bundle; illustrative plan/result are blocked).
- PASSED: `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v` (28 tests in 0.352 s, 0 failures/errors/skips; Python 3.12.16; jsonschema 4.26.0).
- BLOCKED/not run: actual Fusion/MCP preflight, fixture validation, CAM/toolpath generation and human simulation review. No machining inputs were inferred; no CAM writes, NC generation or machine execution occurred.

The archive tests above were run in a clean extracted staging directory, not in an on-workstation Fusion environment. Original archive and earlier versions remain separately available as rollback/reference. No new adapter, planner, or production CAM behavior is included.

## FND-001 installation acceptance (2026-12-17)

- **Status:** PASSED.
- **Approved branch:** `develop/cam-v2` (Enrique explicitly approved creation and publication on this branch in the project chat, 2026-12-17).
- **Installation commit:** [`fc8a4e3ad2d5710f84e84549ba74b22d3ddf7366`](https://github.com/Quique64-API/Fusion360-CAM-Automation/commit/fc8a4e3ad2d5710f84e84549ba74b22d3ddf7366) (parent `977c7772916f8637c5840a371dcc761df7bb56dd`).
- **Installed root tree:** `7e8e07e8b614823f0a104345afb0d313aa66e000`.
- PASSED: complete Git tree matched all seven original tracked files (same path, mode and blob SHA) and all 44 initialization archive files (same path, mode and blob SHA); 51 tracked blobs and no extra files in the installation commit. Git blob SHA-1 IDs were independently computed from archive bytes. No migration or legacy edits.
- OBSERVED: the published `develop/cam-v2` ref pointed to that exact installation commit; `main` remained at the captured baseline.
- PASSED: fetched 11 test inputs directly at the installation commit (all schemas, examples, scripts and tests), checked each Git blob SHA against archive bytes, and reran both documented commands from the reconstructed committed test tree with Python 3.12.16 and jsonschema 4.26.0. Four schemas and examples plus the cross-contract bundle passed; all 28 tests passed (0.377 s, no failures, errors or skips). This is pure test evidence for FND-005 review, not Fusion or execution authorization.

### Reproducible verification

```bash
git fetch origin
git log -1 fc8a4e3ad2d5710f84e84549ba74b22d3ddf7366
git diff --name-status 977c7772916f8637c5840a371dcc761df7bb56dd fc8a4e3ad2d5710f84e84549ba74b22d3ddf7366
git show fc8a4e3ad2d5710f84e84549ba74b22d3ddf7366:MANIFEST.json
# From a checkout of the installation commit with Python + jsonschema:
python scripts/validate_contract_examples.py
python -m unittest discover -s tests -v
```

### Evidence boundary

This evidence record and the live status/backlog update follow the exact v0.3.0 installation as a separate documentation-only change. MANIFEST.json and VALIDATION_RESULTS.json describe the original immutable archive at the installation commit; they are not a manifest or validation report of all later Git revisions. No FND-007 migration/inventory review, Fusion integration, MCP discovery, CAM generation, human review, postprocessing or machine execution was run. FND-009 remains blocked.
