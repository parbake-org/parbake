# Point 8 — Documented: people can use and administer it

**Minimum evidence (spec):**
- A user guide covering every core journey.
- An administration and configuration guide.
- An architecture overview: components, data model and integrations.
- An API reference, if the product exposes an API.

## With repository access
- `docs/`, the docs site source, an OpenAPI/GraphQL schema, architecture documents or ADRs.
- Check each core journey against the user guide: is there a page for it?
- Currency: do the docs match the current version (screens, settings, API)?

## With public information only
- Public documentation site, help centre, API reference, admin guide.
- An architecture overview is rarely public for closed source. If it's absent, the result is
  `unknown` (not `not_met`) unless everything else is clearly present.

## Judging
- Journey-level user docs plus admin docs plus API reference (where relevant), and an
  architecture overview → `met`.
- Documentation clearly out of date for the current major version → `not_met`.
