<p align="center">
  <img src="engz_logo.png" width="280" alt="ENGZ Tactical Radio Logo">
</p>

<h1 align="center">engz</h1>

<p align="center">
  <strong>An execution-only AI skill that strips away conversational fluff and answers with an actionable checklist.</strong>
</p>

Ask "what do I do next" and most assistants give you reassurance, five numbered sections of prose, and a closing offer to help more. `engz` removes everything except the steps: a short bulleted list where every line starts with an imperative verb.

It is a single [`engz/SKILL.md`](engz/SKILL.md) file plus a prompt test suite and deterministic format checker ([`tests/check_output.py`](tests/check_output.py)). Because it is a prompt contract rather than a post-processor, compliance varies by model — see [Status](#status) for tested results and known failure modes.

## Before and after

Prompt (run on `claude-sonnet-5-5`, 2026-12-03):

> I want to apply to a Data Engineer job but I have no dbt experience. What should I do?

Default reply without `engz` (312 words; middle bullets trimmed for length, full opening and closing verbatim):

```text
**Apply anyway.** Most Data Engineer postings list dbt as a "nice to have," and it's one of the easier tools to learn. Close the gap quickly and be honest about it.

**1. Check what the posting actually requires.**
- If dbt sits under "preferred" or "nice to have," apply.
- If it's the core of the role (for example, "analytics engineer, dbt-first"), your odds are lower. Apply anyway if the rest fits.
...
**5. Get your application noticed.**
- Ask for a referral if you know anyone at the company.
- Apply to several roles. Don't wait until you feel fully qualified.

If you share the job posting and your background, I can help tailor your resume bullets and a short dbt practice project plan.
```

Same model with `engz` (`v2.1.0`, verbatim):

```text
- Rewrite CV summary : target Data Engineer's top 3 required skills
- Take dbt Fundamentals : from dbt Labs
- Build 1 pipeline project using dbt, Airflow, and a warehouse like DuckDB or BigQuery
  - Model staging, intermediate, and mart layers
  - Add dbt tests and documentation
- Publish project with README and lineage graph : from GitHub
- Add dbt project and course to CV under Projects
- Map existing SQL and ETL experience to dbt concepts in cover letter
- Apply now without waiting to finish the course
- Follow up after 7 days : from LinkedIn
```

## What it enforces

- No intro, no closing line, no headers, no bold or italics.
- Every bullet (top-level and nested) starts with an imperative verb (`Note:` and `Assume:` are the only label exceptions).
- One action per bullet. Target 15 words or fewer, but clarity wins over brevity.
- At most 10 top-level bullets (including `Note:` and `Assume:` lines). Longer plans group into phases with one level of `  - ` nesting.
- No trailing periods, and no narrated ordering (`first`, `then`, `next`, `finally`, including `, then` inside a bullet).
- Named resources use `[Action] : from [Source]`, with nothing — not even parentheticals — after `[Source]`. Where there is no clean single source, `: from` is dropped.
- A banned-phrase list (`"Hope this helps"`, `"Feel free to"`, `"Here's what you can do"`, `"Let me know if"`, and similar filler).
- Raw JSON on request: a plain JSON array of step strings, with no markdown code fence.

## What it does when a checklist is the wrong answer

`engz` tries not to force a checklist where one hurts the answer:

- **Load-bearing ambiguity:** outputs a single `- Ask:` bullet with one direct question instead of guessing.
- **Routine ambiguity:** states an `- Assume:` bullet up front and gives the steps right below.
- **Verdicts and comparisons:** a single verdict bullet (or one bullet per compared option) carrying a short deciding clause.
- **Code requests:** returns a fenced multi-line code block with at most one bullet above and one below, instead of chopping code across bullets.
- **Exploratory or emotional prompts:** outputs one plain line stating that no single checklist fits, rather than inventing fake steps.

## Install

The skill lives at [`engz/SKILL.md`](engz/SKILL.md).

- **Claude Code:** copy the `engz/` folder to `~/.claude/skills/engz/` (all projects) or `.claude/skills/engz/` (one project).
- **Claude (web or desktop):** upload the `engz/` folder as a custom skill in Claude's skills settings.
- **Cursor and other tools:** paste the body of `engz/SKILL.md` (everything below the YAML frontmatter) into `.cursorrules` or custom instructions.

## Use

Say `"use engz"` at the start of a request, or ask for `"next actions"` or `"the checklist"`. It is built for task lists, setups, and concrete next steps — not open-ended brainstorming or long explanations.

## Status

Current version: **2.1.0** (tested 2026-12-03).

Tested on a 10-prompt scored core subset (plus 2 unscored `OPEN` prompts) from [`tests/prompts.md`](tests/prompts.md), checked with [`tests/check_output.py`](tests/check_output.py) plus manual review for `U3` (imperative verb), `U10` (single action), and `U11` (factual accuracy):

| Model | Scored passed | Full verbatim log | Observed failures |
| --- | :---: | --- | --- |
| `google/gemini-4-carbon` | **10 / 10** | [`gemini-4-carbon-2026-12-03.md`](tests/results/gemini-4-carbon-2026-12-03.md) | None on the 10-prompt subset |
| `openai/gpt-5.6-terra` | **7 / 10** | [`gpt-5-6-terra-2026-12-03.md`](tests/results/gpt-5-6-terra-2026-12-03.md) | `C1` (20 top-level bullets), `D1` (inline-code bullets instead of fenced block), `G2` (`U11`: listed paywalled DataCamp course as free) |
| `anthropic/claude-sonnet-5-5` | **6 / 10** *(up from 4 / 10 on v2.0.0)* | [`claude-sonnet-5-5-2026-12-03.md`](tests/results/claude-sonnet-5-5-2026-12-03.md) | `A3`, `C1`, `E2` (chained two clauses with `, then` on one line), `D1` (inline-code bullets instead of fenced block) |

What `v2.1.0` fixed over `v2.0.0`:
- Counting `Note:` and `Assume:` toward the 10-bullet cap stopped Claude Sonnet from overshooting to 11 top-level bullets on `A3` and `C1`.
- Forbidding parentheticals after `: from [Source]` fixed trailing text leaks like `: from LeetCode (SQL 50 study plan)`.
- Tightening the verdict rule fixed multi-bullet spillover on `B1`.

What still breaks across models:
- **Short code snippets (`D1`):** both `claude-sonnet-5-5` and `gpt-5.6-terra` still prefer 3–8 inline-code bullets over a fenced block when the snippet is only 2–3 lines of pandas.
- **Clause chaining (`U8` / `U10`):** `claude-sonnet-5-5` occasionally joins two actions with `, then` on a single bullet.
- **Long lifecycle roadmaps (`C1`):** `gpt-5.6-terra` ignored the 10-bullet cap on a full SaaS launch plan (20 top-level bullets).

## Running the checker

```bash
# Run built-in unit tests
python3 tests/check_output.py --self-test

# Check a saved model response
python3 tests/check_output.py response.txt
python3 tests/check_output.py --mode code response.txt
python3 tests/check_output.py --mode json response.txt
```

## Contributing

The most useful contribution is a prompt that breaks `engz`, or a case where forcing a checklist makes the answer worse.

- **Found a failure:** open an issue with the prompt, exact model ID, full verbatim output, and which check failed.
- **Adding a test:** add a row to [`tests/prompts.md`](tests/prompts.md) in the existing table format.
- **Changing `engz/SKILL.md`:** bump `metadata.version`, run the test subset before and after, and include both pass counts and verbatim outputs in the pull request.

## License

[MIT](LICENSE) — Author: Jamal El-Shenawy
