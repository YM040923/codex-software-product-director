# GitHub reference scouting

## Contents

1. Search granularity
2. Search decomposition
3. Candidate collection
4. Evaluation matrix
5. Exact-call research
6. Learning boundaries
7. Output contract

## Search granularity

GitHub is not only a source of complete applications. Choose the smallest useful search unit:

- Complete product or adjacent product.
- Single feature or user flow.
- UI component or interaction pattern.
- Architecture boundary or plugin mechanism.
- Exact API, SDK, function, command, header, event, or configuration call.
- Integration with an external service.
- Dockerfile, Compose, CI, packaging, updater, migration, backup, or deployment pattern.
- Unit, integration, end-to-end, accessibility, or visual-regression test.
- Issue, pull request, or commit explaining a bug and its fix.
- Security control or failure pattern.

Do not force a whole-product reference when the task only needs one feature or one correct call.

## Search decomposition

Do not search with the user’s entire sentence. Create several focused queries:

- Product: `local music player`, `docker startup manager`, `markdown to docx`.
- Feature: `drag reorder persistence`, `resume download queue`, `lyrics synchronization`.
- Exact call: symbol, package name, error text, protocol field, event, or configuration key.
- Platform: `windows winui`, `electron desktop`, `android compose`, `chrome extension`, `fnos nas`.
- Architecture: `clean architecture`, `mvvm`, `monorepo`, `plugin system`, `offline first`.
- UI character: `native`, `editorial`, `dense utility`, `media player`, `dashboard`.
- Operational need: `self hosted`, `docker compose`, `auto update`, `migration`, `backup`.
- Test or fix: exact exception text, issue title, failing behavior, or test name.

Search adjacent products when an exact match is unavailable. A calendar may teach dense grid interaction; a download manager may teach queue feedback; a system utility may teach risk confirmation and rollback.

For an exact call, prefer code search over repository-title search.

## Candidate collection

For product, architecture, or UI research, collect at least 10 candidates and shortlist 3–5:

- One product-flow reference.
- One architecture reference.
- One UI/interaction reference.
- One security/deployment reference when relevant.
- Optionally one cautionary reference showing a pattern to avoid.

For a small feature or call, use 2–4 strong evidence sources. At least one should be an official repository, official SDK example, conformance test, or maintained first-party integration when available.

Use:

- GitHub connector/app for authenticated repository metadata and code.
- Repository search for products and architectural candidates.
- Code search for symbols, calls, configuration, tests, and implementation patterns.
- Issue and pull-request search for bugs, version traps, rejected approaches, and fixes.
- Release notes and tags for version-sensitive behavior.
- `gh api` and shallow clones when connector coverage is insufficient.
- Web search only for public discovery or documentation gaps.

## Evaluation matrix

Score 0–4:

| Dimension | Evidence |
|---|---|
| Relevance | Same user job, feature, call, or failure mode |
| Architecture | Clear boundaries, migrations, adapters, maintainable tree |
| UI/UX | Real screenshots, coherent hierarchy, complete states |
| Security | Least privilege, credential handling, auth, updates, threat boundaries |
| Engineering | Tests, CI, lockfiles, releases, issue quality |
| Maintenance | Recent meaningful commits, responsive issues, supported versions |
| Version fit | Example matches the target dependency/runtime version |
| License fit | Compatible license and attribution requirements understood |

Reject evidence that is visually attractive but unrelated, abandoned, unverifiable, version-incompatible, or license-incompatible.

## Exact-call research

For API/SDK/library usage:

1. Identify the dependency and installed or target version.
2. Search the official repository, examples, tests, migration guides, and release notes first.
3. Search code for the exact symbol and common error text.
4. Inspect imports, initialization, surrounding control flow, cleanup, retry, timeout, and error handling.
5. Check related issues and merged pull requests for version-specific traps.
6. Pin evidence to a tag or commit when behavior may change.
7. Adapt the pattern to the current architecture; do not paste an isolated snippet without its assumptions.

Prefer tests and official examples over blog-style snippets. A call that compiles can still be obsolete, insecure, or missing lifecycle handling.

## Learning boundaries

Safe to adapt:

- Information architecture and workflow sequencing.
- Design-token and interaction-state strategy.
- Module boundaries and interface concepts.
- Error, empty, loading, rollback, and permission flows.
- Build, CI, packaging, migration, documentation, and test arrangements.
- Calling sequence, lifecycle expectations, retry, timeout, and validation strategy when independently implemented.

Require license review before copying:

- Source code.
- Icons, images, fonts, names, copy, and screenshots.
- Distinctive component implementations.
- Configuration and build scripts copied verbatim.

For unknown, proprietary, source-available, or restrictive licenses:

- Do not copy code or assets.
- Write a clean independent implementation from requirements and high-level observations.
- Record the reference and the independent design decision.

## Output contract

For product or architecture research:

```markdown
## Reference study

| Project | Role | What to learn | What to avoid | License |
|---|---|---|---|---|

### Decisions adopted
- ...

### Decisions rejected
- ...

### Independent implementation boundary
- ...
```

For a focused feature or API call:

```markdown
## GitHub implementation evidence

| Source | Revision/path | Version | Evidence | Adaptation | License |
|---|---|---|---|---|---|

### Assumptions
- ...

### Error and lifecycle handling
- ...
```

Do not let research become endless browsing. Stop when each required role or implementation question has strong evidence and the design decision is supported.
