# Initialization pack — provenance and approved-decision revision

Baseline source: Initialization Pack for Fusion 360 CAM Automation.pdf, 61 pages.
The initial ZIP was reconstructed from the PDF, not byte-for-byte recovered from an original ZIP. Reconstructed Markdown/JSON and checksum manifest were provided and validated. The uploaded baseline SHA-256 was 7cc1503a4bf7050088abfc512da284ce28f38339655bd39b7b9a6d962618a197.

## Revision 0.2.0 — 2026-12-17

Enrique explicitly approved ADR-0001 and ADR-0003 with the proposed amendments in project chat. ADR-0002 remains proposed and unchanged. The revised pack updates project status, charter, requirements, safety, architecture, roadmap, fixture and validation/runbook documentation, contracts and examples. It adds pure domain/cross-contract validation and synthetic regression tests. ORCHESTRATION_PACK.md and the checksum manifest are regenerated from the revised files.

- The prior illustrative dimensions/identifiers remain non-executable; the examples now record blocked state, not successful CAM generation or observed evidence.
- No actual CAD fixture dimensions, stock placement, cutting values, machine, material, tool or holder are approved or supplied. No applicability rule is approved.
- The synthetic positive/negative test cases are not verified Fusion evidence or actual approvals.
- No GitHub, Fusion, MCP, machine configuration, CAM, toolpath generation or simulation was modified or tested.
- Confirm the current repository name/remote and exact HEAD before installation; the repository is authoritative only once changes are committed by approved Development Workspace workflow.

## Revision 0.3.0 — 2026-12-17

Enrique explicitly approved ADR-0002 with amendments and requested contract/documentation revision and retesting. The supplied v0.2.0 archive SHA-256 is 81258c9a1dc8dc4fc6288c76adc1922db2c3cea1abf0ce9acdaf611e14484ea4. All three ADR decisions are now accepted. This is a breaking contract version bump; the original ZIPs and prior revision record are retained. No Git installation or actual Fusion/MCP run occurred in this revision.
