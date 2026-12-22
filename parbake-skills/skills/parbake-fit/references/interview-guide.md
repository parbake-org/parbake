# Fit interview guide

Aim for 15–30 minutes. Ask two or three questions per turn, never a wall of questions. After
each section, play back a short summary and ask "Is that right? Anything missing?"

## 1. Context
- What does your organisation do, and roughly how big is it (staff, customers, locations)?
- What problem should this software solve? What do you use today, and what's wrong with it?

## 2. Roles
- Who will use it? List the kinds of people: staff roles, managers, administrators,
  customers, partners.
- Roughly how many of each?

## 3. Journeys (the core of the interview)
For each role in turn:
- "Walk me through what a {role} needs to get done with this system, from start to finish."
- Follow up on each task: what triggers it, what the outcome is, what rules apply (approvals,
  limits, deadlines), and how often it happens.
- Turn each task into a journey and play it back:

  > **J-R03 · Approve expense claim** · Manager · *Goal:* approve or reject team claims within
  > policy limits · *Rules:* claims over $1,000 need a second approver.

- Also ask about the edges: "What happens when it goes wrong? Exceptions, corrections,
  cancellations?" These often become separate journeys.

## 4. Priorities
- Go through the list and have the user mark each journey **Must**, **Should** or **Nice**.
- Push back gently if everything is a Must: "If launch were tomorrow, which of these could
  wait a month?"

## 5. Constraints
Ask about:
- hosting: cloud or on-premises, region, data residency;
- integrations: payroll, accounting, identity/SSO, email;
- compliance: privacy laws, industry rules;
- languages and currencies;
- branding;
- data volumes and growth;
- budget range and deadline, if they will share them.

## 6. Target quality
- Explain the ten Parbake points in one line each, and ask which the finished system must meet.
- Default: all the points the product already meets, plus **Secured** and **Operable**.

## Output: `fit-request.yaml`

```yaml
organisation: { summary: "...", size: "..." }
roles: [ { name: Manager, count: 40 } ]
journeys:
  - { id: J-R03, title: Approve expense claim, actor: Manager, goal: "...", rules: ["..."], priority: must }
constraints: { hosting: "...", integrations: ["..."], compliance: ["..."], languages: ["en"], branding: "..." }
target_points: [secured, operable, proven, documented]
```
