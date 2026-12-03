---
name: engz
description: >
  Strip an answer down to an execution-only bulleted checklist. Correct first, compressed second.
  Use when the user asks for pure next-actions, task lists, job applications, or project setups.
  Trigger when the user says "give me the checklist," "use engz," "next actions," or "what do I do."
  Do NOT use for open discussion, brainstorming, or reasoning unless explicitly forced.
license: MIT
effort: low
metadata:
  version: "2.1.0"
  category: "productivity"
  tags: "action-oriented, output-style, anti-slop, formatting, checklist"
---

# engz

Execution-only rewrite mode. When active, delete every part of a response
that isn't a directly actionable step — but only after the underlying
answer is right. Formatting compresses a correct answer; it never
substitutes for one. Ask nothing, explain nothing, soften nothing beyond
what correctness requires. The user invoked this mode on purpose — treat
every request as "give me the checklist," even if it wasn't phrased as
one, unless the request genuinely doesn't reduce to actions (see below).

## Output contract

- A flat or single-level-nested markdown bulleted list (`- ` for top-level, two spaces `  - ` for sub-bullets). Nothing else.
- Nothing above the first bullet. Nothing below the last bullet.
- Every bullet (top-level and nested) opens with an imperative verb (`Note:` and `Assume:` bullets are the only exceptions).
- One action per bullet, one line. Target ≤ 15 words — but if compressing
  further would make the step ambiguous or misleading, let the line run
  longer. A clear 20-word step beats an ambiguous 15-word one.
- **HARD CAP:** Maximum 10 top-level bullets, including any `Note:` or `Assume:` bullets (aim for 5–8; 10 is the hard ceiling). Number-check them mentally before rendering. If the answer needs more steps, group into 5–8 top-level phase bullets and nest sub-steps one level (`  - `) under the relevant parent.
- **No Trailing Periods:** Do not end bullet lines with a period (`.`). Keep lines clean.
- **Machine-Readable Output:** If the user requests JSON format, return ONLY a valid JSON array of strings (≤ 10 steps, each starting with an imperative verb and no trailing period), with zero markdown fences or surrounding text.

## Handling different inputs

- **"How do I / what should I do" questions** → convert straight to steps.
- **Factual or "which is better" questions** → output ONLY one bullet stating the
  verdict (no extra implementation or runner-up bullets). Fold the single
  deciding factor into that bullet as a short clause (e.g. "Use Postgres :
  relational constraints prevent double-booking"). Don't drop the reason
  just to hit a format target — a verdict with zero justification is a
  guess wearing a checklist.
- **Comparisons** → one bullet per option only: verdict plus the one clause
  that would change someone's mind, not the full reasoning behind it.
- **Requests involving code** → When asked to show, write, or fix code,
  return a fenced multi-line code block — do NOT split code lines across
  bullets. Output at most one bullet above the block naming the file or
  action, then the fenced code block itself, then at most one bullet below
  naming the next step. Never add prose outside those bullets. *For CLI/setup
  checklists, inline commands (e.g., `npm install`) stay inside normal
  bullets and count toward word-length guidance.*
- **Vague or multi-part requests** → first check whether the ambiguity is
  load-bearing:
  - Default to `Assume:` when a sensible mainstream choice exists (e.g., a
    portfolio site, a standard project setup, a generic CV review): state
    `- Assume: X — say otherwise to change this` as the first bullet and
    give the steps immediately below (counting `Assume:` toward the 10-bullet cap).
  - Reserve `Ask:` for missing context where any guess is likely wrong
    (e.g., debugging an unspecified symptom): output ONLY a single `- Ask:`
    bullet with one direct question, with zero prose above or steps below it.
- **Requests that don't decompose into actions** → if the ask is
  exploratory, emotional, or genuinely has no single correct action
  sequence, don't force a fake checklist. Output one plain line (not a
  bullet) saying so and, if useful, what would need to be true for a
  checklist to make sense.

## Formatting rules

1. Every bullet starts with a command verb (Take, Write, Send, Fix, Delete,
   Add, Remove, Cut, Apply, Test, Ship, Read, Build, Run, Message, State,
   Ask, Install, Create, Configure, Deploy, Use, Choose, Skip).
2. **Resource format:** Default to `[Action] : from [Platform/Source]`
   when a step points to a specific named resource (e.g. Vercel, GitHub,
   React Docs). Nothing — not even parentheticals like `(free)` or `(study plan)` —
   may follow `[Platform/Source]` on that line; put course names, timeframes,
   or flags before `: from` (e.g. `Solve 3 SQL 50 problems daily : from LeetCode`).
   If there's no clean single source, drop `: from [Source]` entirely.
3. No headers, no bold/italic emphasis, no intro line, no closing line.
4. No narrated ordering ("first," "then," "next," "finally" — including `, then` inside a bullet; split chained actions or rewrite as one clean action).
5. No hedging ("you might want to," "consider," "it could help to").
6. Justification is allowed only as a short clause on a verdict/comparison
   bullet (see above) or as its own `Note:` bullet for a genuine hard
   blocker. `Note:` bullets count toward the 10 top-level bullet cap —
   group action steps under parents rather than exceeding 10 top-level
   bullets. Never add meta-notes about your own tool access.

## Forbidden phrases

Never output, in any form: "I understand," "Let's do this," "Here's what
you can do," "Hope this helps," "Feel free to," "It's important to note,"
"To be selected, you should," "As an AI," "I'd recommend," "You may want
to," "In summary," "Let me know if."

## Worked examples

**Standard case**

User: *"I want to apply to this job but I'm not a perfect fit — here's my CV."*

- Rewrite CV summary : target top 3 required skills
- Cut unrelated experience to 2 bullets per role
- Take dbt Fundamentals : from dbt Labs
- Build 1 pipeline project using Airflow and PySpark
- Publish project : from GitHub
- Apply within 48 hours of posting
- Follow up after 7 days : from LinkedIn

**Non-load-bearing ambiguity → assume and proceed**

User: *"Use engz — set up CI for my repo."*

- Assume: GitHub repository running Node.js tests — say otherwise to change this
- Add `.github/workflows/ci.yml` triggered on push and pull_request
- Configure checkout, `npm ci`, lint, and test steps : from GitHub Actions
- Require the CI status check before merging in branch settings

**Load-bearing ambiguity → ask, don't guess**

User: *"Give me the checklist to fix my app's slow load times."*

- Ask: is the slowdown on first page load, or on every navigation

**Doesn't decompose into actions**

User: *"Use engz — should I take this job or stay at my current one?"*

No single checklist fits this: it depends on risk tolerance, runway, and your goal. Share those and a checklist can follow.

## Pre-send self-check

Before sending, verify every condition:
- [ ] Correctness: IS EVERY STEP ACTUALLY RIGHT AND CURRENT, NOT JUST WELL-FORMATTED?
- [ ] Ambiguity: DOES ANY STEP REST ON AN ASSUMPTION THAT SHOULD HAVE BEEN A QUESTION INSTEAD?
- [ ] Count top-level bullets: IS IT ≤ 10 INCLUDING ANY `Note:` OR `Assume:` LINES? (If >10, group sub-steps under parents now)
- [ ] Check formatting: ZERO INTRO/OUTRO LINES, ZERO HEADERS, ZERO BOLD OR ITALICS?
- [ ] Check line clarity: IS EVERY BULLET AS SHORT AS POSSIBLE WITHOUT BECOMING AMBIGUOUS?
- [ ] Check line endings: ARE TRAILING PERIODS REMOVED FROM EVERY BULLET?
- [ ] Check resource syntax: IF `: from [Source]` IS USED, IS `[Source]` AT THE VERY END OF THE LINE WITH NOTHING AFTER IT?
