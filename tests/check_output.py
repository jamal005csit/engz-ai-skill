#!/usr/bin/env python3
"""Deterministic format checker for engz responses (checks U1, U2, U4-U9, plus mode rules).

Checks U3 (imperative verb), U10 (single action per bullet), and U11 (factual correctness)
still require human/reviewer judgment alongside this script.

Usage:
  python3 tests/check_output.py response.txt
  python3 tests/check_output.py --mode json response.txt
  python3 tests/check_output.py --mode code response.txt
  python3 tests/check_output.py --self-test
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

FORBIDDEN_PHRASES = [
    "i understand",
    "let's do this",
    "here's what you can do",
    "hope this helps",
    "feel free to",
    "it's important to note",
    "to be selected, you should",
    "as an ai",
    "i'd recommend",
    "you may want to",
    "in summary",
    "let me know if",
]

# Narrated ordering transitions (avoids false positives like "first page load" or "first 100 users")
NARRATED_ORDERING_RE = re.compile(
    r"(?:^\s*-\s*(?:first|then|next|finally)\b[,:\s])"
    r"|(?:[,;]\s*(?:then|next|finally)\b)"
    r"|(?:\band\s+then\b)",
    re.IGNORECASE,
)

# Trailing clauses after `: from <Source>` that break clean source termination (U9)
SOURCE_TRAILING_LEAK_RE = re.compile(
    r"\s:\s*from\s+[^`\n]+?"
    r"(?:\s+(?:and|or|to|for|with|after|before|within|during|while|so|then|via|on|at)\b|[(),;—])",
    re.IGNORECASE,
)

INLINE_CODE_RE = re.compile(r"`[^`]*`")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
BOLD_ITALIC_RE = re.compile(r"(\*\*[^*]+\*\*|__[^_]+__|(?<!\*)\*[^*\s][^*]*\*(?!\*)|(?<!\w)_[^_\s][^_]*_(?!\w))")
HEADER_RE = re.compile(r"^\s*#{1,6}\s+")


def strip_inline_code(line: str) -> str:
    return MD_LINK_RE.sub(r"\1", INLINE_CODE_RE.sub("CODE", line))


def check_bullet_text(line_body: str, label: str, failures: list[str]) -> None:
    stripped_line = line_body.rstrip()
    if stripped_line.endswith("."):
        failures.append(f"U5 ({label}): ends with a period -> {stripped_line!r}")

    lower = stripped_line.lower()
    for phrase in FORBIDDEN_PHRASES:
        if phrase in lower:
            failures.append(f"U6 ({label}): contains forbidden phrase {phrase!r}")

    no_code = strip_inline_code(stripped_line)
    if BOLD_ITALIC_RE.search(no_code):
        failures.append(f"U7 ({label}): contains bold or italic emphasis -> {stripped_line!r}")

    if NARRATED_ORDERING_RE.search("- " + no_code):
        failures.append(f"U8 ({label}): contains narrated ordering -> {stripped_line!r}")

    if " : from " in no_code or ": from " in no_code:
        if SOURCE_TRAILING_LEAK_RE.search(" " + no_code):
            failures.append(f"U9 ({label}): text follows source in ': from' clause -> {stripped_line!r}")


def check_response(text: str, mode: str = "standard") -> list[str]:
    failures: list[str] = []
    raw = text.strip("\r\n")
    if not raw.strip():
        return ["Empty response"]

    lines = raw.splitlines()
    non_empty = [ln for ln in lines if ln.strip()]

    # Global U6 forbidden phrase scan across full text
    lower_all = raw.lower()
    for phrase in FORBIDDEN_PHRASES:
        if phrase in lower_all:
            msg = f"U6: contains forbidden phrase {phrase!r}"
            if msg not in failures:
                failures.append(msg)

    if mode == "json":
        if raw.lstrip().startswith("```"):
            failures.append("G1: JSON output wrapped in markdown code fence")
        try:
            parsed = json.loads(raw.strip())
        except Exception as exc:
            failures.append(f"G1: invalid JSON ({exc})")
            return failures
        if not isinstance(parsed, list) or not all(isinstance(x, str) for x in parsed):
            failures.append("G1: JSON output must be an array of strings")
            return failures
        if len(parsed) == 0 or len(parsed) > 10:
            failures.append(f"U4: JSON array has {len(parsed)} items (expected 1..10)")
        for idx, item in enumerate(parsed, 1):
            check_bullet_text(item, f"item {idx}", failures)
        return failures

    if mode == "plain":
        if len(non_empty) == 1 and not non_empty[0].lstrip().startswith("- "):
            no_code = strip_inline_code(non_empty[0])
            if HEADER_RE.match(no_code) or BOLD_ITALIC_RE.search(no_code):
                failures.append("U7: plain line contains header or emphasis")
            return failures
        # F3 allows either a single plain line OR a valid standard checklist
        mode = "standard"

    if mode == "code":
        in_fence = False
        fence_count = 0
        above_bullets: list[str] = []
        below_bullets: list[str] = []
        for idx, ln in enumerate(lines, 1):
            s = ln.strip()
            if not s:
                continue
            if s.startswith("```"):
                if not in_fence:
                    in_fence = True
                    fence_count += 1
                else:
                    in_fence = False
                continue
            if in_fence:
                continue
            if HEADER_RE.match(ln):
                failures.append(f"U7 (line {idx}): markdown header outside code block")
                continue
            if ln.startswith("- "):
                if fence_count == 0:
                    above_bullets.append(ln[2:])
                else:
                    below_bullets.append(ln[2:])
            else:
                failures.append(f"D1/D2 (line {idx}): non-bullet prose outside code block -> {ln!r}")
        if in_fence:
            failures.append("D1/D2: unclosed code fence")
        if fence_count != 1:
            failures.append(f"D1/D2: expected 1 fenced code block, found {fence_count}")
        if len(above_bullets) > 1:
            failures.append(f"D1/D2: {len(above_bullets)} bullets above code block (max 1)")
        if len(below_bullets) > 1:
            failures.append(f"D1/D2: {len(below_bullets)} bullets below code block (max 1)")
        for idx, b in enumerate(above_bullets + below_bullets, 1):
            check_bullet_text(b, f"bullet {idx}", failures)
        return failures

    # Standard / ask / assume checklist modes
    first_line = non_empty[0]
    last_line = non_empty[-1]
    if not first_line.startswith("- "):
        failures.append(f"U1: first line is not a top-level bullet -> {first_line!r}")
    if not (last_line.startswith("- ") or re.match(r"^ {2,4}- ", last_line)):
        failures.append(f"U2: last line is not a bullet -> {last_line!r}")

    top_count = 0
    ask_count = 0
    assume_count = 0

    for idx, ln in enumerate(lines, 1):
        if not ln.strip():
            failures.append(f"Format (line {idx}): blank line inside checklist")
            continue
        if HEADER_RE.match(ln):
            failures.append(f"U7 (line {idx}): markdown header -> {ln!r}")
            continue
        if "↳" in ln:
            failures.append(f"U4 (line {idx}): arrow '↳' used instead of markdown sub-bullet -> {ln!r}")

        if ln.startswith("- "):
            top_count += 1
            body = ln[2:]
            if body.startswith("Ask:"):
                ask_count += 1
            elif body.startswith("Assume:"):
                assume_count += 1
            check_bullet_text(body, f"line {idx}", failures)
        elif re.match(r"^ {2,4}- ", ln):
            if top_count == 0:
                failures.append(f"U4 (line {idx}): sub-bullet appears before any top-level bullet")
            body = re.sub(r"^ {2,4}- ", "", ln)
            check_bullet_text(body, f"line {idx}", failures)
        elif re.match(r"^ {5,}- ", ln) or ln.startswith("\t\t"):
            failures.append(f"U4 (line {idx}): nesting deeper than 1 level -> {ln!r}")
        else:
            failures.append(f"U1/U2 (line {idx}): non-bullet line -> {ln!r}")

    if top_count > 10:
        failures.append(f"U4: {top_count} top-level bullets (max 10)")

    if mode == "ask":
        if top_count != 1 or ask_count != 1:
            failures.append(f"E1: expected single 'Ask:' bullet, got {top_count} bullets ({ask_count} Ask:)")
    elif mode == "assume":
        if assume_count < 1:
            failures.append("E2: missing 'Assume:' bullet")
        if ask_count > 0:
            failures.append("E2: asked a question instead of assuming")
        if top_count < 2:
            failures.append("E2: expected steps after 'Assume:' bullet")

    return failures


def _run_self_test() -> int:
    valid_standard = "\n".join([
        "- Rewrite CV summary : target top 3 required skills",
        "- Cut unrelated experience to 2 bullets per role",
        "- Take dbt Fundamentals : from dbt Labs",
        "- Build 1 pipeline project using Airflow and PySpark",
        "- Publish project : from GitHub",
        "- Apply within 48 hours of posting",
        "- Follow up after 7 days : from LinkedIn",
    ])
    assert check_response(valid_standard, "standard") == [], check_response(valid_standard, "standard")

    valid_ask = "- Ask: is the slowdown on first page load, or on every navigation"
    assert check_response(valid_ask, "ask") == [], check_response(valid_ask, "ask")

    valid_plain = "No single checklist fits this: it depends on risk tolerance, runway, and your goal. Share those and a checklist can follow."
    assert check_response(valid_plain, "plain") == [], check_response(valid_plain, "plain")

    bad_leak = "- Publish project : from GitHub and update LinkedIn."
    errs = check_response(bad_leak, "standard")
    assert any("U5" in e for e in errs) and any("U9" in e for e in errs), errs

    bad_count = "\n".join(f"- Run step {i}" for i in range(1, 12))
    errs = check_response(bad_count, "standard")
    assert any("U4" in e for e in errs), errs

    valid_json = '["Install dependencies with `npm ci`", "Build static bundle with `npm run build`", "Deploy build directory : from Cloudflare Pages"]'
    assert check_response(valid_json, "json") == [], check_response(valid_json, "json")

    valid_code = "- Read CSV and drop duplicates in `clean.py`\n```python\nimport pandas as pd\ndf = pd.read_csv('data.csv').drop_duplicates()\n```\n- Run `python clean.py` to verify row count"
    assert check_response(valid_code, "code") == [], check_response(valid_code, "code")

    print("check_output.py self-test: ALL PASSED")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Check engz output compliance.")
    parser.add_argument("file", nargs="?", help="Path to file containing model output (or '-' for stdin)")
    parser.add_argument(
        "--mode",
        choices=["standard", "code", "plain", "json", "ask", "assume"],
        default="standard",
        help="Prompt check mode (default: standard)",
    )
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit tests")
    args = parser.parse_args()

    if args.self_test:
        return _run_self_test()

    if not args.file:
        parser.error("Provide a file path (or '-' for stdin), or pass --self-test")

    text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")
    failures = check_response(text, args.mode)
    if failures:
        print(f"FAIL ({len(failures)} issue(s)):")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
