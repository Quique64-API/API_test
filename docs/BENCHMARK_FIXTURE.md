# Benchmark Fixture Specification

## Purpose

Provide one deterministic part that supports progressive validation without requiring general feature recognition.

## Geometry

Use a simple prismatic part with:

- one planar top face,
- one rectangular pocket,
- two through holes,
- one external contour. Avoid threads, freeform 3D surfaces, multi-body geometry, probing, 3+2 and turning features. Exact dimensions are intentionally not invented by this pack. Enrique should choose practical dimensions and save the CAD file as a versioned fixture.

## Manual reference

Create a manually verified Manufacturing setup in Fusion using explicitly selected:

- target body,
- fixed stock definition, size and explicit placement relative to model origin,
- WCS orientation and origin,
- explicit machine identity and applicable limits; Fusion machine association only if required by the verified reference, not an implicit default,
- material identity and approved parameter/cutting-data provenance,
- tool library/tool identity,
- facing template/operation. After milestone one acceptance and before coding milestone two, manually extend and review the reference on the same versioned fixture to:
1. Face
2. Pocket
3. Drill
4. Contour

## Frozen evidence

For every benchmark revision record:

- CAD fixture hash/version, document and unique body/occurrence identity,
- Fusion version,
- stock dimensions/mode,
- WCS definition,
- tool IDs and holders,
- template IDs/revisions and approved versioned template or explicit parameter snapshots,
- expected operation count/order,
- screenshots or parameter dumps,
- Enrique's review notes.

## Milestone-one acceptance

Only one new setup and one facing operation are automated. No CAM mutation is authorized for illustrative fixtures. The reference must be manually known-good before coding begins. No cutting parameters are supplied by this document.
