# Local Fusion / MCP Capability Spike Runbook

## Goal

Observe what Enrique's installed Fusion version and local MCP actually expose. ADR-0002 is accepted; FND-009 remains a separate experimental research task. This spike does not assume CAM-write capability or authorize any CAM mutation or path generation.

## Preconditions

- Installed Git revision with accepted ADR-0002, separately approved research handoff and Enrique supervising the actual local Fusion workstation.
- Disposable Fusion test document.
- Fusion desktop open.
- MCP enabled in Fusion preferences if available.
- No machine controller connected.
- No NC/postprocessing task in scope.
- Record exact Git commit before testing.

## Evidence directory

Create `runs/<date>-mcp-spike/` and store:

- `environment.json`
- `mcp-capabilities.json`
- `fusion-snapshot.json`
- `actions.json`
- screenshots if useful
- `notes.md`

## Procedure

1. Record OS, Fusion version/build, repository commit and selected execution client.
2. Confirm the local MCP endpoint/connection from the installed Fusion configuration. Use an approved Streamable HTTP client on the same machine; do not expose the local endpoint remotely. Record the actual configured address/port rather than assuming a documented default.
3. Perform capability discovery and save the raw tool/capability list.
4. Classify discovered capabilities as read-only, write, code-execution, CAM-specific or unknown.
5. Read active document metadata.
6. Read body/component metadata if exposed.
7. Read existing CAM setup/operation metadata if exposed.
8. Determine whether controlled code/API execution is exposed. Record the exact capability name and input/output schema if observed; do not invoke arbitrary code.
9. Only with separate explicit supervisor confirmation, in a disposable fixture, and only if the interface clearly exposes a safe reversible write, optionally perform one non-CAM reversible test such as creating/renaming a disposable object.
10. Do not create or modify CAM or generate toolpaths through MCP during this spike or V1. Promoting MCP to an execution backend requires a subsequent accepted architectural decision and equivalent acceptance gates; a research handoff alone cannot authorize it.
11. Record errors verbatim in the run artifact; do not hide connection/transport failures.

## Pass conditions

The spike passes when environment identity, capability manifest and at least one read-only observation are saved. CAM capability may be `not_observed`; that is a valid outcome. Save raw discovery, read-only observations, classification and errors. Do not represent the spike as a CAM result or as evidence that the direct Python adapter is compatible.

## Decision output

Create a handoff answering:

- What was documented versus observed?
- Can MCP inspect CAM?
- Can MCP invoke controlled code?
- Does discovery document any CAM mutation capability? Do not invoke it.
- Which capabilities are stable enough to use?
- What must remain on the direct Python API adapter? All V1 CAM execution remains there. Record a research handoff only.
