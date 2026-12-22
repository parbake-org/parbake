# Parbaked, not half-baked: the case for unfinished software

The best business software is now the kind that stops on purpose at about 85%, and does that 85% properly. This essay explains why, and what a buyer needs before trusting software that arrives unfinished.

## The last stretch

Anyone who has delivered business software knows the shape of a project. The core gets built, the demo goes well, and then the last stretch begins.

That stretch is everything that makes the software fit one organisation: its branding, its approval rules, the report finance has always had, the link to the system nobody wants to touch. It is rarely hard engineering. It is just specific, and there is a lot of it.

For decades, vendors have handled it in one of two ways. Some build a complete product and ask every customer to adapt to it. Others build bespoke software and charge for every change. Either way, the customer pays for the last stretch, in compromises or in money.

## What changed

AI coding agents are good at exactly the kind of work the last stretch is made of. Adding a field, a screen, a workflow step or a report to a well-structured codebase is now quick, if the codebase lets them.

That condition matters more than the agents do. An agent working on clean, tested, documented code adds a feature and proves it works. An agent working on a tangle adds more tangle, faster.

So the economics have flipped. The last 10–20% used to be the expensive part, so it made sense to build it once and sell it to everyone. Now it is the cheap part, as long as the first 80–90% is built well. The scarce thing is no longer a complete product. It is a base worth finishing.

## Parbaked, not half-baked

Bakers have a word for this. Parbaked bread is baked most of the way in a bakery, then cooled and sent out. A shop or kitchen gives it the last few minutes in its own oven, so it arrives fresh and finished where it is eaten.

Nobody calls parbaked bread half-baked. The hard part, the dough and the structure, is done properly by people with the right equipment. The part that has to happen locally is left for the place that knows its own customers.

Software can work the same way. A parbaked application is built deliberately to about 85%, at production quality. The security, the data model, the tests, the deployment and the core user journeys are done. What is left is the part only the customer can specify, and the customer’s own AI finishes it.

The difference from half-baked is intent and quality. Half-baked software stopped because time or money ran out, and its gaps are wherever they happened to fall. Parbaked software stops by design, its gaps are known and listed, and everything it does include is finished properly.

## How a buyer can trust part-built software

There is an obvious problem. From the outside, parbaked and half-baked software look alike: both are unfinished. A buyer needs a way to tell them apart before committing.

Parbake is that way. It is an open standard with ten production-quality points, each with evidence a buyer can check. A package’s **Parbake Level** is simply how many it meets, from PB0 to PB10.

| Point | What it means |
| --- | --- |
| 1. Journeys | Every user journey is specified, with its role, goal, steps and acceptance criteria |
| 2. Proven | The core journeys are verified by automated tests that drive the real interface |
| 3. Tested | The code itself is tested |
| 4. Deployable | Build and deployment are reproducible |
| 5. Secured | Code, dependencies and the running app have been scanned, with no unresolved critical or high findings |
| 6. Performant | Performance has been tested |
| 7. Operable | It can be run and monitored, and a restore from backup has actually been done |
| 8. Documented | People can use and administer it |
| 9. Finishable | An AI agent has already done a trial finish, guided only by the repository, with every test still passing |
| 10. Compliant | Licences, personal data and accessibility are documented and checked |

The level is a count, not a ladder. A PB8 package might lack performance testing or compliance evidence, and the package says which. That is the point: the gaps are listed, not discovered.

A level is only as good as whoever scored it. So every public Parbake Level says who did. An **accredited** level was scored by an independent Parbake Accredited Assessor and is recorded in a public registry. Anything else, including a vendor scoring its own product, must be labelled **self-assessed**. Both are useful, and a buyer can see at a glance which one they are looking at.

## Scan it yourself

A buyer does not have to wait for anyone else to score a package. The [Parbake Skills](skills.html) let you run the assessment yourself, with your own AI, on any package you are considering. They are free, and they run on your own machine.

How sure the result is depends on what you can show the AI.

- **With the source code**, the AI reads the code, the tests, the build and deployment setup and the documentation. Most findings can be verified against real evidence, so this gives the most reliable level. It is worth asking a vendor for read access to the repository during an evaluation.
- **Without the source code**, the AI works from what is public: the vendor’s website, documentation, public repositories and published reports. That still gives a useful first read, but more findings are only indicated rather than verified, and some points come back as unknown.

Either way, every finding cites the source it came from, and “unknown” is an honest answer, never a guess. The skills only read: they do not run the vendor’s code or scan live systems unless you allow it.

A level you score this way is for your own decision, and it counts as self-assessed. If a vendor wants to advertise a level, that is what [accredited assessment](accreditation.html) is for.

## Will it fit, and how much is left?

Quality is only half of a buyer’s question. The other half is fit: how close is this base to what we actually do, and how much work is left to make it ours?

**[Parbake Fit](fit.html)** answers that by matching journeys, not feature lists. The buyer lists the journeys their people need, with a priority for each. Every one is then matched against the package’s own journeys and classed as covered, needing adaptation, a gap, or a conflict with how the package works.

The result is three numbers on one line:

> **PB8 · Fit 84% · Finish X days**

The level says how well the base is built. The fit says how much of the buyer’s work it already does. The finish says how many days of work are left to make it theirs, known before anyone commits. A must-have conflict is flagged outright, because no amount of finishing fixes software that works against you.

The Parbake Fit Skills do this work in the same way: free, on your own machine, with your own AI, against packages you supply. Your requirements are never sent to us.

## An open standard, and who made it

I created Parbake at ToolTwist, and ToolTwist maintains it. I say so plainly because a standard is only worth anything if people trust where it came from.

That is also why it is open. The specification is free to use under CC BY 4.0, and the tools are open source under Apache 2.0. Any vendor can parbake its software, any buyer can ask for a level, and any qualified firm can become an accredited assessor. ToolTwist is one of those assessors, and it will never attest its own packages.

If you build business software, publish your journeys and your gaps, and let your customers finish the rest. If you buy it, ask the three questions: what level, who scored it, and how much is left. If you think the standard is wrong somewhere, say so: version 0.1 is a draft, and it should be argued with.

Parbaked, not half-baked. The [specification](spec.html), the [skills](skills.html) and the [way to comment](https://github.com/parbake-org/parbake/discussions) are all open.

*Philip Callender created Parbake and maintains the specification. He is CEO of ToolTwist, which owns and runs WBSP, a software catalogue that plans to adopt the standard.*
