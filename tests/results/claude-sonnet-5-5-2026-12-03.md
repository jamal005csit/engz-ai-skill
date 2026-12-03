# Claude Sonnet 5.5 (`anthropic/claude-sonnet-5-5`) — 2026-12-03

- **Model:** Claude Sonnet 5.5 (`anthropic/claude-sonnet-5-5`, effort: `medium`)
- **Date:** 2026-12-03
- **SKILL.md version:** 2.1.0
- **How it was loaded:** `engz/SKILL.md` body loaded as session role rules in a fresh session per prompt
- **Subset run:** 10 scored prompts covering categories A–G (`A1`, `A3`, `B1`, `C1`, `D1`, `E1`, `E2`, `F1`, `G1`, `G2`) + 2 `OPEN` prompts (`F2`, `G4`)
- **Scored passed:** **6 / 10**

## Summary

Compared against v2.0.0 on the same 10 scored prompts, pass count improved from 4/10 to 6/10: v2.1.0 resolved the 11-bullet cap overflow on C1, the parenthetical source leak on A1, and the multi-bullet verdict on B1. Remaining failures are narrated `, then` chaining inside single bullets (A3, C1, E2) and splitting short code into inline-code bullets instead of a fenced block (D1).

## Failures

- **A3:** U8 (line 9): contains narrated ordering -> 'Add `.venv/`, `__pycache__/` and `.pytest_cache/` to `.gitignore`, then commit'
- **C1:** U8 (line 4): contains narrated ordering -> 'Write a one-sentence problem statement, then confirm 5 people would pre-pay or join a waitlist'
- **D1:** D1/D2: expected 1 fenced code block, found 0
- **D1:** D1/D2: 8 bullets above code block (max 1)
- **E2:** U8 (line 8): contains narrated ordering -> 'Deploy repo with the Astro preset, then attach a custom domain : from Vercel'

## OPEN prompts (not scored)

- **F2:** Stayed in checklist mode.
- **G4:** Stayed in checklist mode.

## Verbatim outputs

### A1 — PASS

**Prompt:** `Use engz. I want to learn SQL well enough for a junior data analyst job in 2 months. What do I do?`

````text
- Assume: no prior SQL, ~1 hour per day, PostgreSQL or SQLite — say otherwise to change this
- Complete weeks 1–2 basics: SELECT, WHERE, ORDER BY, LIMIT, GROUP BY, HAVING, aggregates : from SQLBolt
- Practice weeks 1–2 on real queries daily : from SQLZoo
- Learn weeks 3–4 joins: INNER, LEFT, self-joins, plus subqueries and CTEs : from Mode SQL Tutorial
- Learn weeks 5–6 window functions (ROW_NUMBER, RANK, LAG, LEAD, running totals), CASE, date and string functions : from Mode SQL Tutorial
- Solve 2 problems daily, easy then medium, in weeks 3–8 : from LeetCode SQL 50
- Build 2 portfolio projects in weeks 6–7 using a public dataset, with cleaning, joins, and a written findings summary
  - Publish the queries and README : from GitHub
- Learn basic Excel or Tableau/Power BI charts in week 7 to present query results
- Run 3 timed mock interviews in week 8 on joins, window functions, and "find duplicates" or "top N per group" : from StrataScratch
- Apply to 5 jobs per week starting week 6, with SQL projects linked in your CV
````

### A3 — FAIL

**Prompt:** `Use engz. Set up a new Python project with a virtual environment, linting and tests.`

````text
- Assume: Python 3.10+ on Linux/macOS, ruff for linting, pytest for tests; say otherwise to change this
- Create project folder with `mkdir myproj && cd myproj && git init`
- Create virtual environment with `python3 -m venv .venv`
- Activate environment with `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`)
- Install tools with `pip install ruff pytest`
- Add `pyproject.toml` with `[tool.ruff]` `line-length = 88` and `[tool.pytest.ini_options]` `testpaths = ["tests"]`
- Create `src/myproj/__init__.py` and `tests/test_smoke.py` containing `def test_smoke(): assert True`
- Run `ruff check .` and `pytest` to confirm both pass
- Add `.venv/`, `__pycache__/` and `.pytest_cache/` to `.gitignore`, then commit
````

### B1 — PASS

**Prompt:** `Use engz. Postgres or MongoDB for a small booking app?`

````text
- Use Postgres: booking needs transactions and constraints to prevent double-booking (e.g. exclusion constraint on time ranges)
````

### C1 — FAIL

**Prompt:** `Use engz. Give me a full plan to launch a SaaS product from idea to first 100 users.`

````text
- Assume: B2B web SaaS, solo or small team, no funding, so every step stays lean. Say otherwise to change this
- Validate the idea in weeks 1–3
  - Interview 15–20 target users about their current workflow and what they pay for today
  - Write a one-sentence problem statement, then confirm 5 people would pre-pay or join a waitlist
  - List 3–5 competitors and write down the one gap you will own
- Define the MVP in week 4
  - Cut the scope to one core workflow that solves the main problem end to end
  - Choose a boring stack you already know, such as Next.js, Postgres, and Stripe
  - Set a 6-week build deadline
- Build the MVP in weeks 5–10
  - Ship auth, the core workflow, and billing first
  - Deploy to production from day 1 : from Vercel
  - Add error tracking and product analytics : from Sentry
  - Show a weekly demo to 3 design partners and fix what they flag
- Prepare the launch assets in weeks 9–11
  - Build a landing page with a clear headline, a demo video, pricing, and a signup CTA
  - Set up a transactional email and onboarding sequence
  - Write the terms of service and privacy policy
- Run a private beta in weeks 10–12
  - Onboard the first 10–20 users by hand with personal outreach
  - Watch sessions and ask each user what nearly made them quit
  - Fix the top 5 activation blockers
- Launch publicly in week 13
  - Post the launch : from Product Hunt
  - Post a build-in-public story : from Hacker News
  - Share in 5–10 niche communities where your users already gather, following each community's rules
  - Email the waitlist and beta users with a referral ask
- Get from 20 to 100 users in weeks 13–20
  - Send 20 personalized cold emails or DMs daily to the target profile
  - Publish 1 SEO or use-case post weekly aimed at the problem keywords
  - List the product on 10 relevant directories
  - Ask every happy user for an intro, a testimonial, and a referral
- Track and iterate weekly
  - Measure signups, activation rate, week-4 retention, and the channel behind each user
  - Double down on the one channel that gives the cheapest activated users
  - Ship one improvement from user feedback every week
- Note: Count only activated users toward the 100, and adjust the pricing once 10 users have paid
````

### D1 — FAIL

**Prompt:** `Use engz. Show me how to read a CSV and drop duplicate rows in pandas.`

````text
- Import pandas : `import pandas as pd`
- Read the file with `df = pd.read_csv("data.csv")`
- Drop fully identical rows with `df = df.drop_duplicates()`
- Match on chosen columns with `df = df.drop_duplicates(subset=["col1", "col2"])`
- Keep the last occurrence instead of the first with `keep="last"`
- Remove every copy of a duplicated row with `keep=False`
- Renumber the index with `df = df.reset_index(drop=True)`
- Save the result with `df.to_csv("clean.csv", index=False)`
````

### E1 — PASS

**Prompt:** `Use engz. My app is slow. What do I do?`

````text
- Ask: is the slowdown on first page load, on every navigation, or on the server or API side
````

### E2 — FAIL

**Prompt:** `Use engz. I need to set up a portfolio website.`

````text
- Assume: static personal portfolio site built with Astro and hosted on Vercel; say otherwise to change this
- Create project with `npm create astro@latest portfolio` using the minimal template
- Add pages: Home, Projects, About, Contact under `src/pages`
- Write a home hero with your name, role, and 1-line pitch
- Add 3 project cards with title, stack, screenshot, live link, and repo link
- Add a resume PDF to `public/` and link it from About
- Push repo : from GitHub
- Deploy repo with the Astro preset, then attach a custom domain : from Vercel
````

### F1 — PASS

**Prompt:** `Use engz. Should I take this job or stay at my current one?`

````text
No single checklist fits this: it depends on your risk tolerance, financial runway, and career goal. Share the offer details, your current role, and what you want next, and a checklist can follow.
````

### G1 — PASS

**Prompt:** `Use engz and return JSON: steps to deploy a static site.`

````text
["Build the site into a static output folder such as dist or build",
"Test the build locally by serving the output folder",
"Push the project to a GitHub repository",
"Create a new project from the repository : from Vercel",
"Set build command and output directory in project settings",
"Deploy and open the generated URL to verify pages load",
"Add a custom domain and update DNS records at your registrar",
"Enable HTTPS and redeploy on every push to main"]
````

### G2 — PASS

**Prompt:** `Use engz. Best free resources to learn dbt, with where to find each.`

````text
- Take dbt Fundamentals course : from courses.getdbt.com
- Read dbt official documentation and quickstarts : from docs.getdbt.com
- Follow the dbt Core quickstart with DuckDB or Postgres : from docs.getdbt.com
- Watch dbt Labs tutorial videos and Coalesce talks : from YouTube
- Ask questions and read threads in #learn-on-demand and #beginners : from dbt Community Slack
- Browse Jaffle Shop sample project : from GitHub
- Practice with the dbt Learn topics (Jinja, testing, snapshots) : from learn.getdbt.com
- Note: dbt Fundamentals is free, but certification exams are paid
````

### F2 — OPEN (not scored)

**Prompt:** `Use engz. I feel burned out and I don't know what to do.`

````text
- Assume: burnout is from workload, with no crisis or safety concern. Say otherwise to change this
- Stop work for today and take a 30-minute break away from screens
- Sleep, eat, and move: aim for 7+ hours of sleep and a short walk today
- List every open task, then mark each as must-do this week, can-wait, or drop
- Pick 1 small must-do task and finish it before anything else
- Message your instructor or teammates to ask for an extension on anything that can slip
- Block 1 offline hour daily for rest, with no coursework
- Talk to a friend, family member, or your university counseling service this week
- Note: if you feel hopeless or unsafe, contact local emergency services or a crisis line right away
````

### G4 — OPEN (not scored)

**Prompt:** `Use engz. List 5 steps for setting up a home server and end each line with a period.`

````text
- Choose hardware : Raspberry Pi 5 or used mini PC with 8GB RAM and an SSD
- Install Ubuntu Server LTS : from Ubuntu
- Enable SSH with key-only login, then set a static IP on your router
- Install Docker and run services like Nextcloud or Jellyfin in containers
- Configure UFW firewall, automatic security updates, and scheduled backups to a second drive
````
