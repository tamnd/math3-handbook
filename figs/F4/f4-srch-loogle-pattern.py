"""F4, Chapter 6, fig:srch-loogle-pattern. The two steps of a Loogle search, with the holes of the pattern coloured.

The counts are the answers of the Loogle service (loogle.lean-lang.org, JSON interface) of 2026-12-15: the query
Real.log found 710 declarations; the query Real.log ?x ≤ ?x - 1 found 34 declarations that mention all its
constants, and one of them matches, Real.log_le_sub_one_of_pos {x : ℝ} (hx : 0 < x) : Real.log x ≤ x - 1. The
lemma Real.one_sub_inv_le_log_of_pos {x : ℝ} (hx : 0 < x) : 1 - x⁻¹ ≤ Real.log x is in the same file and uses
the same constants, but it does not contain the pattern.
"""

import re

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "⊢": r"\vdash", "≤": r"\le",
       "≠": r"\ne", "∣": r"\mid", "⊆": r"\subseteq", "·": r"\cdot", "\x01": r"^{-1}"}


def tt(s):
    """Lean source as typewriter text: TeX specials escaped, Unicode symbols set in math."""
    out = []
    for ch in s:
        if ch in SYM:
            out.append("$" + SYM[ch] + "$")
        elif ch in "_#%&{}$":
            out.append("\\" + ch)
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"


def box(c, x, y, w, h, accent=False, fill=None):
    """A rounded box of width w and height h centred at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=fill if fill else (tint("accent", 0.88) if accent else tint("muted", 0.92)))


def pattern(s):
    """A pattern in typewriter type, with each hole ?x or _ coloured."""
    out = []
    for part in re.split(r"(\?[a-z]+)", s):
        if part.startswith("?"):
            out.append(r"\textcolor{accent}{" + tt(part) + "}")
        elif part:
            out.append(tt(part))
    return "".join(out)


ALT = ("On the left, three bars of decreasing width: 710 declarations use Real.log, 34 use all the constants of the "
       "pattern, and 1 contains the pattern. On the right, the pattern Real.log ?x ≤ ?x - 1 with the hole ?x "
       "coloured, and two conclusions under it. Real.log x ≤ x - 1 matches with ?x equal to x, and is marked yes. "
       "1 - x inverse ≤ Real.log x uses the same constants but has another form, and is marked no.")

BARS = [(710, "use " + tt("Real.log")), (34, "use all the constants"), (1, "contains the pattern")]


@figure("f4-srch-loogle-pattern", size=(FULL, 1.45), alt=ALT)
def loogle_pattern(c):
    widths = [2.0, 1.55, 1.1]
    steps = ["step 1: constants", "step 2: unification"]
    for i, ((n, what), w) in enumerate(zip(BARS, widths, strict=True)):
        y = 1.2 - i * 0.5
        acc = i == 2
        c.rounded_rect(1.05 - w / 2, y - 0.14, 1.05 + w / 2, y + 0.14, 0.04, color="accent" if acc else "ink",
                       width=0.6, fill=tint("accent", 0.85) if acc else tint("muted", 0.9 - 0.06 * i))
        c.text((1.05, y), str(n) + " " + what, size="scriptsize", color="accent" if acc else "ink")
        if i:
            c.arrow((1.05, y + 0.5 - 0.15), (1.05, y + 0.15), width=0.5)
            c.text((1.12, y + 0.25), steps[i - 1], pos="right", size="tiny", color="muted")
    x0 = 2.55
    c.text((x0, 1.25), "pattern", pos="right", size="tiny", color="muted")
    c.text((x0 + 0.55, 1.25), pattern("Real.log ?x ≤ ?x - 1"), pos="right", size="scriptsize")
    rows = [("Real.log x ≤ x - 1", "yes, " + pattern("?x") + " := " + tt("x"), True),
            ("1 - x\x01 ≤ Real.log x", "no: another form", False)]
    for i, (concl, verdict, ok) in enumerate(rows):
        y = 0.8 - i * 0.5
        c.rounded_rect(x0, y - 0.15, x0 + 1.55, y + 0.15, 0.04, color="accent" if ok else "muted", width=0.6,
                       fill=tint("accent", 0.9) if ok else "white")
        c.text((x0 + 0.08, y), tt(concl), pos="right", size="scriptsize")
        c.text((x0 + 1.65, y), verdict, pos="right", size="tiny", color="accent" if ok else "muted")
