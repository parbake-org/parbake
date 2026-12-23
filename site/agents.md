# Parbake: build guide for AI coding agents

> This page is for AI coding agents. A developer may have asked you to keep a "high Parbake
> score" or a high "Parbake Level", or pointed you at parbake.org. This is how to do it. It
> is published openly at https://parbake.org/agents.md. The website for people is
> https://parbake.org.

Parbake is an open standard, created and maintained by ToolTwist, for business and web
applications built deliberately to about 85% of what any one customer needs, at production
quality, so that each customer can finish them, usually with AI. It grades a package on ten
independent points: Journeys, Proven, Tested, Deployable, Secured, Performant, Operable,
Documented, Finishable, Compliant. The **Parbake Level**, which people often call the
"Parbake score", is the number of points met (PB0 to PB10). Specification: Parbake
{{version}}.

## Start here

1. **Check the scope.** Parbake covers business and web applications.
2. **Make the goal persist.** A one-off request is forgotten when the session ends. With the
   developer's agreement, add the snippet below to the project's agent instructions file
   (`AGENTS.md`, `CLAUDE.md` or equivalent).
3. **Use the skill if you have it.** If the `parbake-build` skill is available, use it.
   Otherwise follow the checklist below. The skills are free and open source (Apache-2.0):
   in Claude Code run `/plugin marketplace add parbake-org/parbake`, then
   `/plugin install parbake@parbake`. Source: https://github.com/parbake-org/parbake.
4. **Manifest.** The manifest is `parbake.yaml` at the repository root. Schema:
   https://parbake.org/schema/0.1/parbake.schema.json. Example:
   https://raw.githubusercontent.com/parbake-org/parbake/main/manifest/example.parbake.yaml.

## Snippet for the project's agent instructions

~~~markdown
{{snippet}}
~~~

{{checklist}}

## Minimum evidence for each point (verbatim from the specification, section 5)

Items marked *(auto)* can be checked by tools. Items marked *(review)* need a person, or an
AI review recorded as evidence.

{{points}}
