# -*- coding: utf-8 -*-
"""Assemble, verify and emit bank.js.

Run: python3 build.py     (from this directory)
Exits non-zero on any broken question, so a bad answer cannot ship.
"""
import json
import pathlib
import sys

import qbank

# import order defines the order questions appear in the bank
import qa1          # noqa: E402,F401  arithmetic lessons 1-4
import qa2          # noqa: E402,F401  rates and algebra lessons 5-8
import qa3          # noqa: E402,F401  number, geometry, modern lessons 9-12
import dilr_di      # noqa: E402,F401
import dilr_lr      # noqa: E402,F401
import varc_rc1     # noqa: E402,F401
import varc_rc2     # noqa: E402,F401
import varc_va      # noqa: E402,F401

QS = qbank.QUESTIONS
SETS = qbank.SETS

SECTIONS = [
    {"id": "qa", "short": "QA", "name": "Quantitative Aptitude",
     "blurb": "Twenty-two questions in 40 minutes, no calculator. Everything here is a method you can do on paper in under two minutes."},
    {"id": "dilr", "short": "DILR", "name": "Data Interpretation & Logical Reasoning",
     "blurb": "Three sets of five questions. The marks are in choosing which set to attempt, then in reading the table faster than the next candidate."},
    {"id": "varc", "short": "VARC", "name": "Verbal Ability & Reading Comprehension",
     "blurb": "Sixteen RC questions and eight verbal ones. The skill is not speed reading; it is holding an argument's shape in your head."},
]

TOPICS = [
    {"id": "arith", "sec": "qa", "name": "Arithmetic", "blurb": "Percentages, ratio, averages, profit and loss."},
    {"id": "rates", "sec": "qa", "name": "Rates and work", "blurb": "Speed, distance, time, work and pipes."},
    {"id": "algebra", "sec": "qa", "name": "Algebra", "blurb": "Equations, inequalities, sequences and logs."},
    {"id": "number", "sec": "qa", "name": "Number system", "blurb": "Remainders, factors, surds and divisibility."},
    {"id": "geometry", "sec": "qa", "name": "Geometry and mensuration", "blurb": "Triangles, circles, areas, volumes, coordinates."},
    {"id": "modern", "sec": "qa", "name": "Counting and probability", "blurb": "Permutations, combinations, dice and cards."},
    {"id": "di", "sec": "dilr", "name": "Data interpretation", "blurb": "Tables, caselets and two-way grids."},
    {"id": "lr", "sec": "dilr", "name": "Logical reasoning", "blurb": "Arrangements, schedules and deduction."},
    {"id": "rc", "sec": "varc", "name": "Reading comprehension", "blurb": "Argument, inference, tone and application."},
    {"id": "va", "sec": "varc", "name": "Verbal ability", "blurb": "Summaries, odd sentence, jumbles, completion."},
]

LESSONS = [
    ("qa-1", "qa", "arith", "Percentages and successive change", "Change on change, and why the base decides the answer"),
    ("qa-2", "qa", "arith", "Ratio, proportion and partnership", "Scaling, mixing and splitting profit"),
    ("qa-3", "qa", "arith", "Averages, mixtures and alligation", "Means that shift, and mixtures that must be balanced"),
    ("qa-4", "qa", "arith", "Profit, loss and discount", "Mark-ups, successive discounts and the wrong-base trap"),
    ("qa-5", "qa", "rates", "Time, speed and distance", "Relative speed, trains and average speed"),
    ("qa-6", "qa", "rates", "Time and work, pipes", "Rates that add, and work left behind"),
    ("qa-7", "qa", "algebra", "Equations and inequalities", "Roots, discriminants, moduli and composition"),
    ("qa-8", "qa", "algebra", "Sequences, series and logs", "AP, GP, telescoping and log arithmetic"),
    ("qa-9", "qa", "number", "Divisibility, remainders and factors", "Cycles, digit sums and prime factorisation"),
    ("qa-10", "qa", "geometry", "Triangles and circles", "Pythagoras, Heron and the angle at the centre"),
    ("qa-11", "qa", "geometry", "Mensuration and coordinates", "Areas, volumes and the distance formula"),
    ("qa-12", "qa", "modern", "Counting and probability", "Choosing, arranging and counting outcomes"),
    ("dilr-1", "dilr", "di", "Tables and caselets", "Read the table, then do the arithmetic once"),
    ("dilr-2", "dilr", "di", "Grids and revenue", "Two-way tables and price times volume"),
    ("dilr-3", "dilr", "lr", "Arrangements and schedules", "Seating and the week's timetable"),
    ("dilr-4", "dilr", "lr", "People, pets and rankings", "Grid puzzles and finishing orders"),
    ("varc-1", "varc", "rc", "Reading: attention and standards", "Two passages on how we measure things"),
    ("varc-2", "varc", "rc", "Reading: forecasting and restoration", "Two passages on judgment under uncertainty"),
    ("varc-3", "varc", "rc", "Reading: automation and translation", "Two passages on skill and interpretation"),
    ("varc-4", "varc", "va", "Summaries and the odd sentence", "Compress an argument, spot the intruder"),
    ("varc-5", "varc", "va", "Order and completion", "Rebuild a paragraph, finish a thought"),
]

# ------------------------------------------------------------------ assemble
questions = {}
order = []
by_lesson = {}
for n, qq in enumerate(QS, start=1):
    lk = qq["lesson"]
    if not lk:
        sys.exit("question with no lesson: %r" % qq["prompt"][:60])
    qid = "%s-%02d" % (lk, len(by_lesson.setdefault(lk, [])) + 1)
    rec = {
        "id": qid, "sec": next(l[1] for l in LESSONS if l[0] == lk),
        "topic": qq["topic"], "lesson": lk, "diff": qq["diff"],
        "prompt": qq["prompt"], "opts": qq["opts"], "ans": qq["ans"],
        "exp": qq["exp"],
    }
    if qq["why"]:
        rec["why"] = qq["why"]
    if qq["set"]:
        rec["set"] = qq["set"]
    questions[qid] = rec
    order.append(qid)
    by_lesson[lk].append(qid)

lessons = []
for lid, sec, topic, title, blurb in LESSONS:
    qs = by_lesson.get(lid, [])
    if not (6 <= len(qs) <= 12):
        sys.exit("lesson %s has %d questions" % (lid, len(qs)))
    lessons.append({"id": lid, "sec": sec, "topic": topic, "title": title,
                    "blurb": blurb, "qs": qs})

# ------------------------------------------------------------------ checks
fail = []
for qid, q in questions.items():
    if len(q["opts"]) != 4:
        fail.append((qid, "not 4 options"))
    if not (0 <= q["ans"] < 4):
        fail.append((qid, "answer index out of range"))
    if len({o.strip().lower() for o in q["opts"]}) != 4:
        fail.append((qid, "duplicate options"))
    if len(q["exp"]) < 60:
        fail.append((qid, "explanation too short"))
    if q.get("set") and q["set"] not in SETS:
        fail.append((qid, "missing stimulus"))
    if q["topic"] not in {t["id"] for t in TOPICS}:
        fail.append((qid, "unknown topic " + q["topic"]))
if fail:
    for f in fail:
        print("FAIL", f)
    sys.exit(1)

# answer-position balance (a bank where the answer is always B is a bad bank)
from collections import Counter
pos = Counter(q["ans"] for q in questions.values())
spread = {k: round(100 * v / len(questions)) for k, v in sorted(pos.items())}
for k in range(4):
    if spread.get(k, 0) < 12:
        print("warning: answer letter", "ABCD"[k], "is only", spread.get(k, 0), "% of the bank")

# ------------------------------------------------------------------ checkpoints
checkpoints = {}
for t in TOPICS:
    pool = [q for q in questions.values() if q["topic"] == t["id"]]
    pool.sort(key=lambda q: (q["diff"], q["id"]))
    if len(pool) < 6:
        continue
    # six questions spread across the difficulty range
    picks, n = [], len(pool)
    for i in range(6):
        picks.append(pool[min(n - 1, round(i * (n - 1) / 5))]["id"])
    seen, uniq = set(), []
    for pid in picks:
        if pid not in seen:
            seen.add(pid)
            uniq.append(pid)
    checkpoints[t["id"]] = {"qs": uniq}

# ------------------------------------------------------------------ placement
placement = []
for s in SECTIONS:
    pool = [q for q in questions.values() if q["sec"] == s["id"]]
    pool.sort(key=lambda q: (q["diff"], q["id"]))
    n = len(pool)
    for i in range(5):
        placement.append(pool[min(n - 1, round(i * (n - 1) / 4))]["id"])
placement = list(dict.fromkeys(placement))

bank = {
    "built": "2026-12-22",
    "sections": SECTIONS,
    "topics": TOPICS,
    "lessons": lessons,
    "sets": SETS,
    "questions": questions,
    "checkpoints": checkpoints,
    "placement": placement,
}

root = pathlib.Path(__file__).resolve().parent.parent
payload = json.dumps(bank, ensure_ascii=False, separators=(",", ":"))
web_out = root / "docs" / "bank.js"
web_out.write_text("/* generated by build/build.py - do not edit by hand */\nwindow.RW=" + payload + ";\n", encoding="utf-8")
app_out = root / "app" / "src" / "bank.js"
app_out.write_text("// generated by build/build.py - do not edit by hand\nconst BANK = " + payload + ";\nexport default BANK;\n", encoding="utf-8")
out = web_out

counts = Counter(q["sec"] for q in questions.values())
print("questions:", len(questions), dict(counts))
print("lessons:", len(lessons), "sets:", len(SETS), "checkpoints:", len(checkpoints), "placement:", len(placement))
print("answer letter spread:", spread)
print("wrote", out, "%.1f KB" % (out.stat().st_size / 1024))
