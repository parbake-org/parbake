# Parbake

**Parbake** is an open standard for **parbaked software**: business and web applications
built on purpose to about 85%, at production quality, so that each customer can finish them
with AI to fit them exactly. It was created, and is maintained, by **ToolTwist**.

- The **Parbake Level** (for example "PB8") counts how many of ten production-quality points a
  package meets.
- **Parbake Fit** scores how well a package matches one organisation's user journeys and
  estimates the work to finish it.

> **PB8 · Fit 84% · Finish X days**

Website: **https://parbake.org** (version 0.1, a draft for public comment).

## What's here
| Folder | What it is |
|---|---|
| [spec/](spec/) | The standard ([Parbake v0.1](spec/parbake-v0.1.md)) and the [Parbake Fit v0.1](spec/parbake-fit-v0.1.md) method. |
| [manifest/](manifest/) | The JSON Schema for `parbake.yaml`, with [a fictional example](manifest/example.parbake.yaml). |
| [parbake-skills/](parbake-skills/) | The **Parbake Skills** and **Parbake Fit Skills**: AI skills you run yourself, on your own machine, with your own AI. |
| [site/](site/) | Source of parbake.org. |
| [collateral/](collateral/) | Printable one-pager. |
| [GOVERNANCE.md](GOVERNANCE.md) | Stewardship, disclosure, licences and how changes are made. |

## Run the skills yourself
In Claude Code:
```
/plugin marketplace add parbake-org/parbake
/plugin install parbake@parbake
```
Other options, including the Claude apps and other agents, are in
[parbake-skills/README.md](parbake-skills/README.md).

The skills evaluate only the packages you give them. A result you produce yourself is an
**estimate**, or, for your own package with evidence linked for every point you count, a
**self-assessed** level. Only a Parbake Accredited Assessor can score an **accredited Parbake Level**.

## Comment on the standard
- **Questions, ideas and general comments:** start a
  [discussion](https://github.com/parbake-org/parbake/discussions).
- **A specific change to the spec:** open an issue with the
  [spec change template](https://github.com/parbake-org/parbake/issues/new?template=spec-change.yml),
  or a pull request.

Proposed changes to the normative text get 14 days of public comment before release
(see [GOVERNANCE.md](GOVERNANCE.md)).

## Building the website
```
pip install markdown
python3 site/build.py        # writes site/dist/
```
Every push to `main` rebuilds and deploys parbake.org through GitHub Pages
([workflow](.github/workflows/pages.yml)).

## Licences
- Specification and website text: [CC BY 4.0](LICENSE-SPEC).
- Schema, skills, scripts and site code: [Apache-2.0](LICENSE).

Parbake was created by ToolTwist. ToolTwist also operates WBSP, a software catalogue that uses
Parbake, and is one of the Parbake Accredited Assessors. It never attests its own packages.
