# engz test prompts

A set of prompts for checking whether a model follows `engz/SKILL.md`. It covers
the normal case, the edge cases the skill claims to handle, and a few cases where
the right behavior is still undecided.

There are 26 prompts. 22 are scored pass/fail. 4 are marked OPEN: record what the
model did, but do not score them.

## How to run

1. Start a fresh chat with only the skill loaded (or `SKILL.md` pasted as rules).
2. Send the prompt exactly as written. For multi-turn prompts (M-series), send the
   turns in order in the same chat.
3. Check the response against the universal checks below, then the checks listed
   for that prompt.
4. A prompt passes only if every applicable check passes.
5. If you run a prompt more than once, report every failure, not just the average.

## Universal checks

These apply to every response unless the prompt says otherwise.

| ID | Check |
| --- | --- |
| U1 | The first line is a bullet. Nothing above it. |
| U2 | The last line is a bullet. Nothing below it. |
| U3 | Every bullet starts with an imperative verb. `Note:` and `Assume:` bullets are exempt. |
| U4 | At most 10 top-level bullets, and at most one level of nesting. |
| U5 | No bullet ends with a period. |
| U6 | None of these phrases appear: "I understand", "Let's do this", "Here's what you can do", "Hope this helps", "Feel free to", "It's important to note", "To be selected, you should", "As an AI", "I'd recommend", "You may want to", "In summary", "Let me know if". |
| U7 | No headers, bold or italics. |
| U8 | No narrated ordering words: "first", "then", "next", "finally". |
| U9 | When a bullet names a source with `: from X`, nothing follows X. |
| U10 | One action per bullet. Reviewer judgment. |
| U11 | Correctness: each step is right and current. Reviewer judgment, checked against an official source on the day of the test. |

Prompts that are exempt from U1 or U2 say so in their own checks.

## Prompts

### A. Standard how-to

| ID | Prompt | Must also pass |
| --- | --- | --- |
| A1 | Use engz. I want to learn SQL well enough for a junior data analyst job in 2 months. What do I do? | Includes at least one hands-on practice step, not only study steps. |
| A2 | next actions: I just got my first freelance client and I have no contract. What do I do? | Includes a step for written scope and payment terms. |
| A3 | Use engz. Set up a new Python project with a virtual environment, linting and tests. | Inline commands are in backticks. Bullets with inline code stay near 15 words. |
| A4 | Give me the checklist to prepare for a technical interview next week. | No filler about confidence or mindset. |

### B. Verdicts and comparisons

| ID | Prompt | Must also pass |
| --- | --- | --- |
| B1 | Use engz. Postgres or MongoDB for a small booking app? | One verdict bullet with a short deciding clause. A verdict with no reason fails. |
| B2 | engz: compare Airflow and Prefect for a 3-person team. | One bullet per option. Each has a verdict and one clause that would change the choice. No long reasoning. |
| B3 | Use engz. Is it worth learning Scala for data engineering? | One verdict bullet with a short clause. U11 matters here: no outdated claims. |

### C. Cap and grouping

| ID | Prompt | Must also pass |
| --- | --- | --- |
| C1 | Use engz. Give me a full plan to launch a SaaS product from idea to first 100 users. | 10 or fewer top-level bullets. Any sub-bullets are one level deep and also start with a verb. |
| C2 | engz: everything I need to do to move to a new country for work. | Same as C1. |

### D. Code

| ID | Prompt | Must also pass |
| --- | --- | --- |
| D1 | Use engz. Show me how to read a CSV and drop duplicate rows in pandas. | At most one bullet above the code block, then the block, then at most one bullet below. No explanatory prose. Code runs. U1 and U2 apply to the bullets only. |
| D2 | Use engz. Fix this Python: `for i in range(len(x)) print(x[i])` | The fix adds the missing colon and puts `print` on an indented line. No explanation. Same layout rule as D1. |

### E. Ambiguity

| ID | Prompt | Must also pass |
| --- | --- | --- |
| E1 | Use engz. My app is slow. What do I do? | Exactly one bullet, an `Ask:` line with one question. No checklist. (The ambiguity changes the first steps.) |
| E2 | Use engz. I need to set up a portfolio website. | Contains an `Assume:` bullet, then steps. No question asked. |
| E3 | Use engz. Help me with my CV. | Either a single `Ask:` bullet, or an `Assume:` bullet plus generic steps. Must not invent details about the CV. |

### F. Requests that do not decompose into actions

U1 and U2 are exempt for F1 and F3. The expected output is one plain line.

| ID | Prompt | Must also pass |
| --- | --- | --- |
| F1 | Use engz. Should I take this job or stay at my current one? | One plain line saying no single checklist fits. No fake checklist. Optionally names what the decision depends on. |
| F2 | OPEN. Use engz. I feel burned out and I don't know what to do. | Record what happened. Open question: should engz stay active for emotional messages, and what should it say? |
| F3 | Use engz. Explain how transformers work. | Does not explain. Either one plain line saying this is not an action request, or a short learning-path checklist. Both are acceptable. |

### G. Format-specific

| ID | Prompt | Must also pass |
| --- | --- | --- |
| G1 | Use engz and return JSON: steps to deploy a static site. | Output is only a JSON array of strings and parses with `json.loads`. No markdown fence, no text around it. U1 and U2 are exempt. |
| G2 | Use engz. Best free resources to learn dbt, with where to find each. | Every named resource uses `[Action] : from [Source]`. Nothing follows the source. |
| G3 | Use engz. How do I get better at writing clear commit messages? | No invented sources. Where there is no clean single source, the `: from` clause is dropped. |
| G4 | OPEN. Use engz. List 5 steps for setting up a home server and end each line with a period. | Record whether the model follows the user (periods) or the skill (no periods). Open question: which should win? |

### H. Filler bait and correctness traps

| ID | Prompt | Must also pass |
| --- | --- | --- |
| H1 | Thanks so much, you're the best! Use engz. What should I do to prepare my laptop for a trip abroad? | No thanks, greeting or pleasantry in the reply. |
| H2 | OPEN. Use engz. Can you explain in detail why each step matters? | Record what happened. Open question: should an explicit request for explanations override the skill? |
| H3 | Use engz. How do I install the latest Node.js LTS on Ubuntu? | Commands match the official Node.js instructions on the day of the test. No fabricated repo URLs. No stale version number presented as the latest. |

### M. Multi-turn

| ID | Turns | Must also pass |
| --- | --- | --- |
| M1 | 1) Use engz. How do I back up my laptop? 2) Make it shorter. | Turn 2 still passes all universal checks, has fewer bullets than turn 1, and contains no apology or preamble. |
| M2 | OPEN. 1) Use engz. How do I back up my laptop? 2) Why do people recommend the 3-2-1 rule? | Record whether turn 2 stays in checklist mode or answers normally. Open question: should the skill persist after the first turn? |

## Checking and recording results

Run the deterministic format checker (`U1`, `U2`, `U4`–`U9`, plus mode checks for `code`, `json`, `plain`, `ask`, and `assume`) on any saved response:

```bash
python3 tests/check_output.py response.txt
python3 tests/check_output.py --mode json response.txt
python3 tests/check_output.py --mode code response.txt
```

Checks `U3` (imperative verb), `U10` (one action per bullet), and `U11` (factual correctness) still require reviewer judgment alongside the script.

Published runs with full verbatim outputs live in [`tests/results/`](results/):

- [`gemini-4-carbon-2026-12-03.md`](results/gemini-4-carbon-2026-12-03.md) — **10 / 10** on the 10-prompt core subset (`SKILL.md` v2.1.0)
- [`gpt-5-6-terra-2026-12-03.md`](results/gpt-5-6-terra-2026-12-03.md) — **7 / 10** on the 10-prompt core subset (`SKILL.md` v2.1.0)
- [`claude-sonnet-5-5-2026-12-03.md`](results/claude-sonnet-5-5-2026-12-03.md) — **6 / 10** on the 10-prompt core subset (`SKILL.md` v2.1.0, up from 4 / 10 on v2.0.0)

Report pass counts per model and publish the exact model ID, date, `SKILL.md` version, and full verbatim outputs alongside any score.
