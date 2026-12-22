# Point 4 — Deployable: build and deploy are reproducible

**Minimum evidence (spec):**
- One documented command builds the application from a clean checkout.
- Deployment is defined as code.
- Configuration comes from the environment and is documented.
- Database migrations are automated, and demo seed data is provided.

## With repository access
- Build: README install section, `Makefile`, `package.json` scripts, `Dockerfile`.
- Deployment as code: `docker-compose.yml`, Helm charts, Kubernetes manifests,
  Terraform/Pulumi/CDK, platform configuration (e.g. `vercel.json`, `fly.toml`).
- Configuration: `.env.example` or equivalent, with every variable documented. Look for
  secrets hard-coded in config files; that also matters for *Secured*.
- Migrations (Prisma, Flyway, Alembic, Rails, Django, etc.) and seed scripts.
- With permission to execute, try a clean build in a sandbox and record what happened.

## With public information only
- Self-hosting documentation, published container images (Docker Hub/GHCR),
  marketplace one-click deploys.
- **Hosted-only SaaS with no self-host option: `not_met`.** Note "hosted-only". Buyers can't
  deploy or finish it themselves.

## Judging
- Install steps that need manual undocumented fixes, or depend on the vendor's private
  infrastructure → `not_met`.
