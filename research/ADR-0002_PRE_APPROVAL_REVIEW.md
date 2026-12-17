> Historical pre-approval decision review (2026-12-17). Approval was subsequently granted; the authoritative decision is docs/decisions/ADR-0002-execution-surfaces.md. Validation results below refer to the 0.2.0 baseline, not 0.3.0.

# ADR-0002 — Execution Surfaces
## Decision review & proposed amendments — FND-003

**Date:** 2026-12-17  
**Owner / approving supervisor:** Enrique  
**Reviewed baseline:** Fusion_360_CAM_Initialization_Pack_v0.2.0.zip  
**Baseline SHA-256:** 81258c9a1dc8dc4fc6288c76adc1922db2c3cea1abf0ce9acdaf611e14484ea4  
**Decision status:** PROPOSED — explicit supervisor approval required.  
**Runtime spike (FND-009):** BLOCKED — no access to the supervisor's local Fusion installation or configured desktop MCP endpoint.

## 1. Decision to approve

1. Use the in-process local Fusion Python API as the sole reference CAM execution surface for V1. A script or add-in executed inside Fusion hosts `adsk.core`, `adsk.fusion` and `adsk.cam`; ordinary host Python runs the pure planner, checks and tests, not those Autodesk calls.
2. Keep the local Fusion MCP experimental. Permit capability discovery and read-only observations under the separately approved spike work item, on a disposable document; optionally conduct a separately confirmed reversible non-CAM test per the runbook. Do not use MCP to create/modify CAM, generate paths for V1, or bypass the direct adapter. Promoting it to a V1 execution backend requires separately accepted architectural change and evidence of the same gates. A capability name or documentation claim is not proof of installed behavior.
3. Exclude Fusion Compute from V1 as already required by ADR-0001. Reconsider only through a subsequent accepted scope/architecture decision after the local pipeline proves its acceptance criteria. Fusion Data MCP is data-oriented, not a CAM execution backend.
4. Keep job, plan, result, validation and deterministic domain/planner logic transport-independent; isolate Autodesk-specific behavior and unit conversion behind adapters. The host/operator explicitly selects the controlled document and approves execution, and the adapter fails closed on unknown capability, version, or input. No silent fallback to MCP or Compute.
5. Acceptance of this ADR is architecture approval only. It neither accepts FND-009 nor authorizes CAM mutation, postprocessing, NC, machine execution, arbitrary command/code evaluation, or controller connection. ADR-0001 and ADR-0003, the benchmark, input provenance, read-only preflight, approved milestone-specific implementation handoff, exact operations, asynchronous completion and manual simulation review remain mandatory.

## 2. Evidence matrix

| Surface | Documented by Autodesk | Observed on Enrique's installed Fusion | Proposed V1 disposition |
|---|---|---|---|
| Local Python API | Native CAM setup/operation functionality and operation-scoped asynchronous toolpath generation; run within Fusion | Not observed | Reference backend |
| Desktop Fusion MCP | Local live-desktop Streamable HTTP server, CAD inspection/modeling and commands, dynamic discovery | Not observed. Exact CAM read/write and controlled-code tool availability unresolved | Experimental discovery/read-only; no CAM writes |
| Fusion Compute MCP | Authenticated headless cloud sessions with documented CAM setup, operation/template capabilities; public beta; tool discovery | Not observed, and not run | Excluded from V1 |
| Fusion Data MCP | Cloud-based managed Fusion data access, e.g. projects and items | Not observed, and not run | Data only; not execution |

**Inference:** Local Python isolates execution and offers the most direct, inspectable mapping between the accepted job/plan/result contracts and the documented CAM API. Existing Python legacy modules can inform later approved extraction, not be silently reused. Desktop MCP may later offer a useful bounded interface but its command abstraction and dynamically changing tools introduce a separate compatibility problem. Compute introduces cloud session, access/license, persistence and API variability in addition to transport; its documented CAM capability does not alter scope.

Documentation consulted on 2026-12-17 (vendor pages; documentation only, not integration run):
- Autodesk, [Introduction to the CAM API](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/CAMIntroduction_UM.htm).
- Autodesk, [CAM.generateToolpath](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/cam_CAM_generateToolpath.htm).
- Autodesk, [Autodesk Fusion MCP Server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_autodesk_fusion_mcp_server_html.html).
- Autodesk, [Connecting to the desktop server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html).
- Autodesk, [Fusion MCPs overview](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm).
- Autodesk, [Fusion Compute MCP Server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionComputeMcp/files/ADSKMCP_FusionComputeMcp_autodesk_fusion_compute_mcp_html.html).
- Autodesk, [Connecting to Compute (public beta)](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionComputeMcp/files/ADSKMCP_FusionComputeMcp_connecting_to_the_fusion_compute_mcp_server_html.html).

## 3. Record of checks

| Check | Status | Evidence |
|---|---|---|
| v0.2.0 ADR-0002 consistency with accepted ADRs | OBSERVED | Proposed decision is consistent; Compute explicitly excluded by ADR-0001, and ADR-0003 applies to every surface |
| Four Draft 2020-12 schemas and examples | PASSED | `python scripts/validate_contract_examples.py`; all four valid; illustrative plan and result both blocked |
| Pure regression tests | PASSED | `python -m unittest discover -s tests -v`; 19 test methods passed |
| Runtime availability in this workspace | OBSERVED | Linux x86_64 scratch workspace, `adsk` module not available, no observed Autodesk/Fusion process, no exposed Fusion-specific tool; not Enrique's Fusion workstation |
| Exact installed Git commit | BLOCKED | Extracted archive is not a Git checkout; no installed branch/HEAD verified |
| Desktop MCP capability manifest | BLOCKED | No access to configured local endpoint on user's machine |
| Direct Python API, CAM and simulation verification | BLOCKED | No accessible running Fusion session or reviewed benchmark; no actual Fusion action attempted |

The passing pure checks are not runtime authorization and do not establish Fusion compatibility. The uploaded archive is unchanged. No repository writes, edits to legacy code, Fusion mutations, NC or postprocessing occurred.

## 4. Follow-up for Development Workspace (requires approved decision/handoff)

Review and align the accepted ADR, ARCHITECTURE.md, PROJECT_STATUS.md, docs/SPRINT_0_BACKLOG.md, docs/INSTALLATION_RUNBOOK.md, docs/VALIDATION.md, docs/CONTRACTS.md and generated aggregate/manifests as applicable. FND-003 closes only after Enrique records approval and the decision is installed in Git under the approved workflow.

Important contract gap: current `result.schema.json` permits both `fusion_local_python` and `fusion_local_mcp` for successful and certain failed CAM results; implementation `handoff.schema.json` requires ADR-0001 and ADR-0003 but not ADR-0002. Do not interpret these shapes as authority. Under the proposed decision, plan/implementation authorization must require all three accepted ADR IDs and enforce the local Python surface before any CAM-writing action; CAM-result assertions must reject a local-MCP execution as accepted V1 execution. Preserve distinct capability-spike research artifacts for MCP (no CAM-result success). Assess a versioned schema/domain update, migration, examples and positive/negative regressions rather than silently modifying the 0.2.0 contracts. Test that blocked/unapproved paths do not dispatch; test unsupported surfaces, absent ADR-0002, missing evidence, and explicit operation order. No synthetic result grants real authorization.

## 5. FND-009 execution work package (separate approval)

**Objective:** observe and record the real local desktop MCP capabilities, with direct Python API remaining the reference.  
**Owner:** Enrique (workstation supervisor), MCP Research/Development Workspace as appropriate.  
**Dependencies:** accepted ADR-0002, installed Git revision and exact commit, approved spike handoff, Fusion desktop running, configured server, disposable document and disconnected machine/controller.  
**Procedure:** follow `docs/runbooks/FUSION_MCP_CAPABILITY_SPIKE.md`. On the actual desktop go to Preferences → General → API; enable MCP if available and record the actual displayed address/port. The vendor's documented default is `http://127.0.0.1:27182/mcp`, not a verified workstation endpoint. Use an approved Streamable HTTP client on that same host, not a remotely exposed bridge. Record version/build/OS/client/Git commit. Discover and save raw tools with schemas. Classify read-only, write, code, CAM, unknown. Invoke only a clearly read-only metadata operation, then inspect body and CAM metadata if exposed; record exact output/errors. If a controlled-code capability is exposed, record its schema; do not run arbitrary code. No CAM creation or path generation. A reversible non-CAM write is optional only with explicit approval and a disposable fixture.  
**Expected evidence:** `runs/<date>-mcp-spike/environment.json`, `mcp-capabilities.json`, `fusion-snapshot.json`, `actions.json`, `notes.md`, optional screenshots (no secrets). Use the real commit, document identity and endpoint from the actual workstation.  
**Pass condition:** saved environment identity and raw tool metadata, at least one read-only observation, capability classification and explicit limitations. A missing CAM capability is a legitimate finding; absence of an actual read-only observation cannot pass.  
**Decision handoff:** distinguish documented/observed/inferred; whether the server can read CAM, whether it exposes controlled code or CAM mutation, which capabilities can be relied on, which remain with the direct API. Do not infer capability from an unrelated cloud API.  
**Safety impact:** no changes to real CAM documents or mechanical systems; no NC, postprocessing or controller access.

## 6. Approval

- Proposed outcome: accept with the amendments in §1.
- Enrique approved: false (pending explicit reply).
- Approval date: null.
- FND-003: review completed; decision pending.
- FND-009: blocked until workstation prerequisites and approved spike handoff.
- FND-012 and CAM implementation: not authorized by this review.
