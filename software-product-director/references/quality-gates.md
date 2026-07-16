# Quality gates

## Contents

1. Release levels
2. Blocking rules
3. Scorecard
4. Six recurring failure modes

## Release levels

- `BLOCKED`: Critical security, data-loss, trust, licensing, or packaging risk.
- `INTERNAL`: Useful for the developer, but missing public-facing hardening or documentation.
- `BETA`: Core flows work; known limitations are explicit; rollback exists.
- `READY`: All required gates pass with evidence.

## Blocking rules

Stop release when any of these exists:

- Unauthenticated remote management of containers, processes, files, credentials, or configuration.
- System-wide trust changes for test certificates or unsigned update paths.
- Secrets committed to source or synchronized through inappropriate storage.
- Electron remote content with Node integration or disabled isolation.
- Arbitrary upload/read/extract paths without limits and containment.
- Missing license for public distribution or unclear rights to bundled assets.
- No recovery path for destructive or privileged actions.

## Scorecard

Score each area from 0 to 4:

| Area | 0 | 2 | 4 |
|---|---|---|---|
| Product | Feature dump | Main flow exists | Thesis, non-goals, validated workflows |
| Architecture | Monolith | Partial layers | Cohesive domain boundaries and adapters |
| UI/UX | Generic template | Consistent controls | Deliberate hierarchy and verified states |
| Security | Implicit trust | Some protections | Explicit threat model and least privilege |
| Testing | Manual only | Unit tests | Boundary, integration, regression, packaging |
| Release | Ad hoc | Basic README/CI | Reproducible, documented, signed/verified |

`READY` requires no area below 3 and no blocking rule.

## Six recurring failure modes

1. **Features before product structure**: Reduce to three critical flows.
2. **Large mixed-responsibility files**: Split by domain behavior and state ownership.
3. **No visual system**: Define tokens and representative components first.
4. **Generated material not removed**: Delete demos, showcase pages, debug collectors, stale plans, and unused dependencies.
5. **Security ends at “runs locally”**: Model deployment, LAN exposure, credentials, updates, and privileged actions.
6. **Inconsistent repository publication**: Align naming, versions, licenses, screenshots, CI, releases, and limitations.
