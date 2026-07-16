# GitHub reference scouting

## Contents

1. Search decomposition
2. Candidate collection
3. Evaluation matrix
4. Learning boundaries
5. Output contract

## Search decomposition

Do not search with the user’s entire sentence. Create several focused queries:

- Product: `local music player`, `docker startup manager`, `markdown to docx`.
- Platform: `windows winui`, `electron desktop`, `android compose`, `chrome extension`, `fnos nas`.
- Architecture: `clean architecture`, `mvvm`, `monorepo`, `plugin system`, `offline first`.
- UI character: `native`, `editorial`, `dense utility`, `media player`, `dashboard`.
- Operational need: `self hosted`, `docker compose`, `auto update`, `migration`, `backup`.

Search adjacent products when an exact match is unavailable. A calendar may teach dense grid interaction; a download manager may teach queue feedback; a system utility may teach risk confirmation and rollback.

## Candidate collection

Collect at least 10 candidates, then shortlist 3–5:

- One product-flow reference.
- One architecture reference.
- One UI/interaction reference.
- One security/deployment reference when relevant.
- Optionally one cautionary reference showing a pattern to avoid.

Use:

- GitHub connector/app for authenticated repository metadata and code.
- `gh search repos`, `gh api`, and shallow clones when connector coverage is insufficient.
- Web search only for public discovery or documentation gaps.

## Evaluation matrix

Score 0–4:

| Dimension | Evidence |
|---|---|
| Product relevance | Same user job and critical flow |
| Architecture | Clear boundaries, migrations, adapters, maintainable tree |
| UI/UX | Real screenshots, coherent hierarchy, complete states |
| Security | Least privilege, credential handling, auth, updates, threat boundaries |
| Engineering | Tests, CI, lockfiles, releases, issue quality |
| Maintenance | Recent meaningful commits, responsive issues, supported versions |
| License fit | Compatible license and attribution requirements understood |

Reject candidates that are visually attractive but architecturally unrelated, abandoned, unverifiable, or license-incompatible.

## Learning boundaries

Safe to adapt:

- Information architecture.
- Workflow sequencing.
- Design-token strategy.
- Module boundaries and interface concepts.
- Error, empty, loading, rollback, and permission flows.
- Build, CI, packaging, migration, and documentation practices.

Require license review before copying:

- Source code.
- Icons, images, fonts, names, copy, and screenshots.
- Distinctive component implementations.
- Configuration and build scripts copied verbatim.

For unknown, proprietary, source-available, or restrictive licenses:

- Do not copy code or assets.
- Write a clean independent implementation from product requirements and high-level observations.
- Record the reference and the independent design decision.

## Output contract

Before implementation, produce:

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

Do not let reference research become endless browsing. Stop when each required role has one strong candidate and the design decisions are supported.
