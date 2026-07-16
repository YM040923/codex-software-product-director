# Security direction

## Contents

1. Universal controls
2. Containers and NAS
3. Desktop and Electron
4. Browser extensions
5. Files, uploads, and AI services
6. Release and update security

## Universal controls

- Document assets, actors, entry points, trust boundaries, privileged operations, and recovery.
- Use deny-by-default authorization.
- Validate input at the boundary and encode output for its context.
- Apply request, upload, concurrency, timeout, and resource limits.
- Avoid logging credentials, tokens, document contents, or personal paths.
- Keep secrets out of ordinary config, synced preferences, examples, and diagnostics.

## Containers and NAS

- Treat Docker socket access as root-equivalent control.
- Do not combine public binding, Docker socket access, and unauthenticated mutation APIs.
- Do not treat a `:ro` Docker socket mount as read-only API access; the socket can still issue mutating Docker requests.
- Never recommend `chmod 666 /var/run/docker.sock`.
- Prefer Unix sockets, gateway authentication, loopback binding, or a mutually authenticated proxy.
- Add CSRF/origin protection when a browser controls privileged actions.
- Reject placeholder/default administrator passwords during startup.
- Drop capabilities, use read-only filesystems where possible, pin images, and document volumes.
- Provide audit logs and explicit rollback for start/stop/delete/reconfigure operations.

## Desktop and Electron

- Keep `nodeIntegration` off, `contextIsolation` on, `sandbox` on, and `webSecurity` on.
- Expose narrow, validated preload APIs.
- Do not load arbitrary remote content into a privileged renderer.
- Store secrets in OS credential storage.
- Quote process arguments and avoid shell mode.
- Never install test certificates into a system root store.

## Browser extensions

- Prefer `activeTab` and optional host permissions over `<all_urls>`.
- Request site access at runtime.
- Validate messages and sender context.
- Keep sensitive values in local storage, not synchronized storage.
- Avoid HTML string injection; use DOM construction or strict escaping.
- Restrict externally connectable origins and content-script activation.

## Files, uploads, and AI services

- Enforce byte limits before reading request bodies.
- Validate file signatures, not only extensions.
- Prevent path traversal and archive expansion outside a dedicated directory.
- Limit decompressed size and entry count.
- Explain when document/image content leaves the device.
- Validate configurable base URLs and prevent unintended local-network access when relevant.

## Release and update security

- Pin or lock dependencies.
- Pin package-manager versions inside container builds; do not install an unbounded latest version that can disagree with the lockfile.
- Produce hashes and, where practical, signed artifacts.
- Verify updates before installation.
- Keep signing keys out of CI logs and repositories.
- Publish security contact and supported-version policy.
