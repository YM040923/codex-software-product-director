# Repository and release quality

## Required public repository surface

- README with product thesis, screenshots, supported platforms, installation, usage, limitations, privacy/security notes, and development commands.
- Correct LICENSE and third-party notices.
- SECURITY.md with reporting channel and supported versions.
- Lockfiles and reproducible build instructions.
- CI for lint/type/static analysis, tests, build, and packaging.
- Version source of truth shared by package metadata and release process.
- Changelog or release notes tied to verified behavior.

## Remove before release

- Component showcases not part of the product.
- Generator-specific folders and debug collectors.
- Local absolute paths and personal machine references.
- Placeholder copy, mock credentials, demo-only routes, unused dependencies.
- Stale roadmaps that claim completed behavior incorrectly.
- Source-recovery or ownership claims not supported by evidence.

## Screenshot set

Include:

- Primary flow.
- Dense/realistic data.
- Empty or first-run state.
- Error/recovery state when important.
- Light/dark themes if supported.
- Relevant desktop/mobile window sizes.

## Container release

Document:

- Ports and default bind address.
- Authentication and first-run credential setup.
- Volumes and sensitive files.
- Docker socket or privileged access.
- Upgrade, backup, rollback, and uninstall.
- Image tags, digest pinning, and architecture support.
