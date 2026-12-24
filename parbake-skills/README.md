# Parbake Skills and Parbake Fit Skills

Free AI skills for evaluating business and web software against **Parbake**, an open standard
created and maintained by [ToolTwist](https://parbake.org). **Run them yourself, on your own
machine, with your own AI.** Your code, documents and requirements go only to the AI you
choose, under your own agreement with its provider. Nothing is sent to ToolTwist or
parbake.org.

**Par-baking** is how bakeries supply fresh bread at scale: each loaf is baked about 80% of the
way, then finished in the shop's own oven. **Parbaked software** works the same way. It is built
on purpose to roughly 85%, at production quality, and finished to fit each customer, usually
with AI. Parbake grades how well a package is built (the **Parbake Level**, 0–10). It also
measures how well a package fits your organisation (**Fit**) and how much work is left to
finish it (**Finish**):

> **PB8 · Fit 84% · Finish X days**

## The skills

| Set | Skill | For | What it does |
|---|---|---|---|
| Parbake Skills | `parbake-assess` | Buyers, reviewers | Assesses one product on the ten points (or just one point) from its repository or public information. Gives an honest estimated range, e.g. "PB 5–8 (est.)", and extracts the product's user journeys. |
| Parbake Fit Skills | `parbake-fit` | Buyers | Interactive interview to capture your required journeys, then matches them across products: fit %, must-have coverage, a finish estimate, and a work order an AI agent can use to finish the software. |
| Parbake Skills | `parbake-manifest` | Publishers | Writes `parbake.yaml` for your own app, adds a **self-assessed** badge, and lists what to do to raise your level. |
| Parbake Skills | `parbake-build` | Developers | While your AI agent writes the app, keeps the evidence for each point growing with the code: journeys, e2e tests, docs, accessibility, coverage. Adds a snippet to your `AGENTS.md`/`CLAUDE.md` so every session works towards a high level. |

The ten points: **Journeys · Proven · Tested · Deployable · Secured · Performant · Operable ·
Documented · Finishable · Compliant.**

## Install

**Claude Code**
```
/plugin marketplace add parbake-org/parbake
/plugin install parbake@parbake
```

**Claude apps (claude.ai / desktop):** upload each skill's zip (from the [releases page](https://github.com/parbake-org/parbake/releases)) under
Settings → Capabilities → Skills.

**Other agents** that support the Agent Skills `SKILL.md` format: copy the folders under
`skills/` to wherever your agent loads skills from.

Then ask, for example:
- "Do a Parbake assessment of <product>."
- "Which of these three CRMs fits us best? Interview me first."
- "Make our app parbaked."
- "As we develop, keep a high Parbake Level."

## Notes
- The scripts (`parbake_level.py`, `fit_score.py`) need only Python 3's standard library. The
  skills still work without them; the AI then shows its arithmetic instead.
- The skills read websites and code but **never run a product's code or scan live systems
  without your explicit permission**.
- **The skills evaluate only the packages you give them.** They never search for, suggest or
  recommend products. Choosing what to evaluate is your organisation's research.
- An assessment of someone else's product is an **estimate** ("PB 5–8 (est.)"), not a
  certification. A level you score for your own package, including with these skills, may be
  shown as **self-assessed** only when every point you count has its evidence linked, dated and
  less than 180 days old. Otherwise it is only an estimate ("PB8 (est.)"). To advertise an **accredited
  Parbake Level**, a vendor must have it scored by an independent Parbake Accredited Assessor;
  the accredited badge names the assessor and links to the public registry (see parbake.org).
- Spec: Parbake v0.1. Licence: Apache-2.0 (skills); CC BY 4.0 (specification).
