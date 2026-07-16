# Architecture direction

## Contents

1. Boundary model
2. File and module heuristics
3. Application-type guidance
4. AI-specific failure patterns

## Boundary model

Prefer these conceptual boundaries when scale warrants them:

- Presentation: views, components, accessibility, display state.
- Application: use cases, commands, orchestration, validation.
- Domain: business rules and stable models.
- Infrastructure: persistence, network clients, filesystem, Docker, process control.
- Platform adapters: Electron, WinUI, browser extension, NAS gateway, mobile services.

Dependencies should point toward stable domain/application contracts. Keep vendor payloads and platform APIs out of UI components.

## File and module heuristics

Investigate when:

- A UI file exceeds about 500 lines.
- A service/controller exceeds about 800 lines.
- One file owns navigation, persistence, networking, dialogs, and business rules.
- A single file exceeds 15% of the project’s handwritten source.
- Styles require repeated `!important`, fixed offsets, or selector escalation.

These are review triggers, not automatic split commands. Split by responsibility and change cadence.

## Application-type guidance

### Desktop

- Use ViewModel/controller boundaries.
- Keep update, installer, shell execution, and credential storage outside views.
- Treat window behavior, deep links, file associations, and IPC as platform adapters.

### Web service

- Separate route parsing, authorization, application use cases, and persistence.
- Centralize request limits, errors, authentication, logging, and migrations.

### Browser extension

- Separate popup/settings, content script, service worker, and shared protocol.
- Validate every message type.
- Keep permissions and secrets minimal.

### Container/NAS tool

- Separate management API from container runtime adapter.
- Default to loopback or Unix socket.
- Make authentication, audit logging, and rollback first-class.

## AI-specific failure patterns

- Installing every component-library primitive.
- Keeping generated showcase and demo routes.
- Adding generic chat, analytics, maps, cloud storage, or databases without a core-flow need.
- Producing parallel implementations instead of replacing the old path.
- Creating many plans/specs while leaving runtime code incomplete.
- Treating passing tests as evidence that module boundaries are sound.
