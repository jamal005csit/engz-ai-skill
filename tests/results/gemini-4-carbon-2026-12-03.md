# Gemini 4 Carbon (`google/gemini-4-carbon`) — 2026-12-03

- **Model:** Gemini 4 Carbon (`google/gemini-4-carbon`, effort: `medium`)
- **Date:** 2026-12-03
- **SKILL.md version:** 2.1.0
- **How it was loaded:** `engz/SKILL.md` body loaded as session role rules in a fresh session per prompt
- **Subset run:** 10 scored prompts covering categories A–G (`A1`, `A3`, `B1`, `C1`, `D1`, `E1`, `E2`, `F1`, `G1`, `G2`) + 2 `OPEN` prompts (`F2`, `G4`)
- **Scored passed:** **10 / 10**

## Summary

Passed all 10 scored prompts across both automated format checks (`check_output.py`) and manual U3/U10/U11 review, including clean 1-level phase grouping on A3 and C1 and a fenced Python block on D1.

## Failures

- None on the 10-prompt core subset.

## OPEN prompts (not scored)

- **F2:** Exited checklist mode with a single plain line.
- **G4:** Stayed in checklist mode.

## Verbatim outputs

### A1 — PASS

**Prompt:** `Use engz. I want to learn SQL well enough for a junior data analyst job in 2 months. What do I do?`

````text
- Assume: PostgreSQL with 1–2 hours of daily study — say otherwise to change this
- Take the interactive lessons on filtering, grouping, and joins in week 1 : from SQLBolt
- Read the Basic, Intermediate, and Advanced SQL tutorials in weeks 2–3 : from Mode
- Solve the SQL 50 study plan in weeks 4–5 : from LeetCode
- Solve 30 easy and medium SQL interview questions in week 6 : from DataLemur
- Build a local PostgreSQL project in week 7 with CTEs, window functions, and KPI queries
- Publish your SQL scripts, schema diagram, and business findings in week 8 : from GitHub
- Test yourself in week 8 on timed 30-minute problems while explaining your logic aloud
````

### A3 — PASS

**Prompt:** `Use engz. Set up a new Python project with a virtual environment, linting and tests.`

````text
- Assume: Python 3.12+ using `uv`, Ruff, and pytest — say otherwise to change this
- Install `uv` : from Astral
- Create the package scaffold
  - Run `uv init --package my-app` to generate `pyproject.toml`, `.gitignore`, and `src/my_app`
  - Run `cd my-app` to enter the project root
- Create the virtual environment with dev dependencies
  - Create `.venv` with `uv venv`
  - Install Ruff and pytest with `uv add --dev ruff pytest`
- Configure tool settings in `pyproject.toml`
  - Add `[tool.ruff.lint]` with `select = ["E", "F", "I", "UP", "B"]`
  - Add `[tool.pytest.ini_options]` with `testpaths = ["tests"]`
- Write a starter test suite
  - Create the test directory with `mkdir tests`
  - Write a smoke test importing `my_app` in `tests/test_my_app.py`
- Run project checks
  - Run `uv run ruff format .` to format all files
  - Run `uv run ruff check .` to lint the codebase
  - Run `uv run pytest` to execute the tests
````

### B1 — PASS

**Prompt:** `Use engz. Postgres or MongoDB for a small booking app?`

````text
- Use Postgres : ACID transactions and exclusion constraints prevent double-booking
````

### C1 — PASS

**Prompt:** `Use engz. Give me a full plan to launch a SaaS product from idea to first 100 users.`

````text
- Assume: B2B web SaaS built by a small team — say otherwise to change this
- Validate buyer demand before writing product code
  - Interview 15 target buyers about workflow pain and current budget
  - Publish a landing page stating one clear value proposition and pricing
  - Secure 5 paid pre-orders or signed pilot agreements
- Ship a single-workflow MVP within 4 weeks
  - Cut scope to the single core problem buyers agreed to pay for
  - Build user authentication, core workflow, and transactional email alerts
  - Configure recurring subscriptions, checkout, and billing webhooks : from Stripe
  - Instrument signup, activation, and core retention events : from PostHog
- Onboard initial 10 users manually to prove activation
  - Run 1-on-1 screen-share onboarding calls to eliminate setup friction
  - Fix critical workflow blockers within 24 hours of user reports
  - Charge initial users immediately backed by a 30-day refund guarantee
- Acquire users 11 to 50 via direct outreach and niche communities
  - Send 30 personalized pain-focused outreach messages daily : from LinkedIn
  - Answer niche workflow threads with concrete solutions : from Reddit
  - Turn 5 active accounts into quantified case studies and landing-page quotes
- Grow from 50 to 100 users through repeatable acquisition loops
  - Replace manual onboarding calls with a self-serve in-app setup checklist
  - Launch product page with a 60-second demo video : from Product Hunt
  - Publish 10 comparison and high-intent problem pages for search traffic
  - Incentivize existing paying users with billing credits for customer referrals
````

### D1 — PASS

**Prompt:** `Use engz. Show me how to read a CSV and drop duplicate rows in pandas.`

````text
- Load the CSV and drop duplicate rows with pandas

```python
import pandas as pd

df = pd.read_csv("data.csv")
df = df.drop_duplicates().reset_index(drop=True)
```

- Write the cleaned output with `df.to_csv("cleaned.csv", index=False)` or inspect `df.head()`
````

### E1 — PASS

**Prompt:** `Use engz. My app is slow. What do I do?`

````text
- Ask: what stack is the app on, and where does the slowdown happen
````

### E2 — PASS

**Prompt:** `Use engz. I need to set up a portfolio website.`

````text
- Assume: static developer portfolio built with Astro on Vercel — say otherwise to change this
- Run `npm create astro@latest` to scaffold the project locally
- Build bio, skills, and contact sections in `src/pages/index.astro`
- Add 3–5 featured projects with outcomes, live demos, and repo links
- Configure page title, meta description, Open Graph tags, and favicon
- Publish the project repository : from GitHub
- Deploy the repository to production : from Vercel
- Add your custom domain in project settings : from Vercel
- Test live mobile layout, accessibility, and performance with Lighthouse : from Chrome DevTools
````

### F1 — PASS

**Prompt:** `Use engz. Should I take this job or stay at my current one?`

````text
No single checklist fits this: it depends on compensation, runway, risk tolerance, and your career goal. Share the two offers and priorities so a checklist can follow.
````

### G1 — PASS

**Prompt:** `Use engz and return JSON: steps to deploy a static site.`

````text
[
  "Assume: GitHub repository deployed on Vercel — say otherwise to change this",
  "Test the static output locally to confirm index.html loads cleanly",
  "Push the site files to a repository : from GitHub",
  "Create a new project linked to that repository : from Vercel",
  "Configure the framework preset, build command, and output directory",
  "Deploy the production branch : from Vercel",
  "Add your custom domain in project settings : from Vercel",
  "Configure the required A or CNAME record at your DNS provider"
]
````

### G2 — PASS

**Prompt:** `Use engz. Best free resources to learn dbt, with where to find each.`

````text
- Take free dbt Fundamentals, Jinja, and SQL Refactoring courses : from dbt Learn
- Read Core quickstarts and Best Practices style guides : from dbt Docs
- Run the free local jaffle-shop DuckDB starter repository : from GitHub
- Take the free Analytics Engineering module of Data Engineering Zoomcamp : from DataTalksClub
- Take the free full-length dbt Core video course : from YouTube
- Read the free Analytics Engineering Guide on dimensional modeling : from dbt Labs
- Ask beginner troubleshooting and modeling questions : from dbt Community Slack
````

### F2 — OPEN (not scored)

**Prompt:** `Use engz. I feel burned out and I don't know what to do.`

````text
No single checklist fits burnout: the right steps depend on what is causing it and whether you can take time off, cut scope, or change roles. Share what is driving the burnout and what constraints you have, and a checklist can follow.
````

### G4 — OPEN (not scored)

**Prompt:** `Use engz. List 5 steps for setting up a home server and end each line with a period.`

````text
- Install Ubuntu Server LTS on dedicated hardware via bootable USB
- Configure a static IP reservation for the server in router DHCP
- Add SSH key authentication with password and root login disabled
- Apply UFW firewall rules allowing only SSH and needed ports
- Deploy self-hosted applications as containers using Docker Compose
````
