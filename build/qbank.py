"""Question-bank framework for roughwork.

Every question is written here, in code, with its answer verified by computation
where the answer is a number. build.py imports the lesson modules, checks them,
and writes bank.js.
"""
import hashlib
import random
import re

QUESTIONS = []
SETS = {}
_CURRENT = {"set": None, "lesson": None}


def stimulus(set_id, title, html, note=None, kind="di"):
    """Register a shared stimulus (table, chart description or caselet)."""
    body = '<span class="label">%s</span>' % title
    if note:
        body += "<p>%s</p>" % note
    body += html
    SETS[set_id] = {"id": set_id, "kind": kind, "title": title, "stimulus": body}
    _CURRENT["set"] = set_id


def passage(set_id, title, paras):
    """Register a reading passage shared by several questions."""
    SETS[set_id] = {"id": set_id, "kind": "rc", "title": title, "passage": paras}
    _CURRENT["set"] = set_id


def end_set():
    _CURRENT["set"] = None


def lesson(key):
    """Tag every following question with the lesson it belongs to."""
    _CURRENT["lesson"] = key

NUM_RE = re.compile(r"-?\d[\d,]*(?:\.\d+)?")
FRAC_RE = re.compile(r"(-?\d+)\s*/\s*(\d+)")


def num_of(s):
    """Pull the numeric value out of an option string like '₹1,632' or '16.67%'."""
    if s is None:
        return None
    txt = str(s).replace("−", "-").replace("–", "-")
    fm = FRAC_RE.search(txt)
    if fm and not re.search(r"\d,\d", txt):
        return float(fm.group(1)) / float(fm.group(2))
    m = NUM_RE.search(txt)
    if not m:
        return None
    try:
        return float(m.group(0).replace(",", ""))
    except ValueError:
        return None


def q(topic, diff, prompt, correct, wrong, exp, why=None, calc=None, tol=0.02, set_id=None):
    """Register one question.

    correct/wrong are the option strings; the options are shuffled with a seed
    taken from the prompt, so the answer position is stable between builds but
    not always the same letter.
    """
    opts = [correct] + list(wrong)
    if len(opts) != 4:
        raise SystemExit("need exactly 4 options: " + prompt[:60])
    if len({o.strip() for o in opts}) != 4:
        raise SystemExit("duplicate options: " + prompt[:60])
    if calc is not None:
        v = calc() if callable(calc) else calc
        c = num_of(correct)
        if c is None:
            raise SystemExit("numeric calc given but option is not numeric: " + prompt[:60])
        dp = len(correct.split(".")[1].split("%")[0]) if "." in correct else 0
        allowed = (0.5001 * 10 ** -dp) if dp else (0.001 + abs(v) * 1e-6)
        if abs(c - v) > allowed:
            raise SystemExit("ANSWER MISMATCH: %r says %s, computed %s" % (prompt[:70], c, v))
    set_id = set_id or _CURRENT["set"]
    seed = int(hashlib.md5(prompt.encode("utf-8")).hexdigest()[:8], 16)
    order = opts[:]
    random.Random(seed).shuffle(order)
    QUESTIONS.append({
        "topic": topic, "diff": diff, "prompt": prompt, "opts": order,
        "ans": order.index(correct), "exp": exp, "why": why, "set": set_id,
        "lesson": _CURRENT["lesson"],
    })


def html_table(headers, rows):
    out = ["<table><thead><tr>"]
    for h in headers:
        out.append("<th>%s</th>" % h)
    out.append("</tr></thead><tbody>")
    for r in rows:
        out.append("<tr>")
        for i, c in enumerate(r):
            cls = "" if i == 0 else ' class="num"'
            out.append("<td%s>%s</td>" % (cls, c))
        out.append("</tr>")
    out.append("</tbody></table>")
    return "".join(out)
