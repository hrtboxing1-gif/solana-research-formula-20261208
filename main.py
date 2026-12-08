#!/usr/bin/env python3
"""The Daily Solana Research Formula - a make.fun bounty entry.

The entry is a practical AI workflow formula for automating daily Solana
market research and alerting: named data sources, the daily checks in
order, numeric trigger thresholds, dynamic adjustment, and dedup plus
alert routing. The formula itself lives in entry.txt next to this script;
this program reads it, checks it against the competition gate (1 to 600
characters of UTF-8 text), and writes it to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Standard library only. No network access, no outside files, no randomness:
the same input always produces the same output.
"""
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_FILE = HERE / "entry.txt"
MAX_CHARS = 600
MIN_CHARS = 1
REQUIRED_SECTIONS = ("数据源", "执行顺序", "触发阈值", "动态调整", "去重")


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_formula():
    text = ENTRY_FILE.read_text(encoding="utf-8")
    if not text.strip():
        fail("entry.txt is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        fail(f"the formula is {len(text)} characters; "
             f"the gate allows {MIN_CHARS} to {MAX_CHARS}")
    for section in REQUIRED_SECTIONS:
        if section not in text:
            fail(f"the formula is missing the required section: {section}")
    # The sections must appear in the workflow's own order: sources first,
    # then the execution order, then thresholds, then adjustment, then dedup.
    positions = [text.index(section) for section in REQUIRED_SECTIONS]
    if positions != sorted(positions):
        fail("the formula sections are out of order")
    # Exactly four numbered trigger thresholds, each carrying a real number
    # (a multiple, a dollar amount, a percentage, or a lock-up duration).
    threshold_lines = [line for line in text.splitlines()
                       if re.match(r"^[1-9]\.\s", line)]
    if len(threshold_lines) != 4:
        fail(f"expected 4 numbered trigger thresholds, "
             f"found {len(threshold_lines)}")
    for line in threshold_lines:
        if not re.search(r"\d", line):
            fail(f"threshold without a numeric value: {line}")
    # The dynamic-adjustment line must name both directions with a
    # percentage each, or the formula cannot adapt to quiet vs violent days.
    if "上浮" not in text or "下浮" not in text:
        fail("the dynamic adjustment must cover both up and down moves")
    if len(re.findall(r"[上下]浮\d+%", text)) != 2:
        fail("each dynamic adjustment needs a percentage")
    # Alert routing must name both priority levels, or nothing is routed.
    if "P1级" not in text or "P2级" not in text:
        fail("the alert routing must name both P1 and P2 levels")
    return text


def main():
    formula = load_formula()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(formula, encoding="utf-8")
    written = out_path.read_bytes()
    if written.decode("utf-8") != formula:
        fail("the written entry does not match entry.txt")
    if len(written) != len(formula.encode("utf-8")):
        fail("the written entry's byte length does not match entry.txt")
    print(formula)
    print(f"wrote the {len(formula)}-character formula to {out_path}")


if __name__ == "__main__":
    main()
