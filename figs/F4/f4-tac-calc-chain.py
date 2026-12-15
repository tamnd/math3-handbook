"""F4, Chapter 3, fig:tac-calc-chain. A calc chain and the relation it proves.

The program keeps the steps of the calc proof of 2ab <= a^2 + b^2 from Section 3.5 with their relations. It
composes the relations as the Trans instances do (= then <= gives <=), checks that the result is <=, and checks
each step on a grid of rational points, with exact fractions.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ",
       "⊢": r"\vdash", "·": r"\cdot", "≤": r"\le", "≠": r"\ne", "∑": r"\Sigma", "←": r"\leftarrow", "▸": r"\triangleright",
       "₁": r"_1", "₂": r"_2", "₃": r"_3"}


def tt(s):
    """Lean source as typewriter text: TeX specials escaped, Unicode symbols set in math."""
    out = []
    for ch in s:
        if ch in SYM:
            out.append("$" + SYM[ch] + "$")
        elif ch in "_#%&{}$":
            out.append("\\" + ch)
        elif ch == "|":
            out.append(r"\textbar{}")
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == "~":
            out.append(r"\~{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"


def box(c, x, y, w, s, h=0.26, accent=False, size="footnotesize"):
    """A rounded box of width w and height h centred at (x, y) with Lean text s."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else tint("muted", 0.92))
    c.text((x, y), tt(s), size=size)

STEPS = [("2 * a * b", None, None),
         ("2 * a * b + 0", "=", "by ring"),
         ("2 * a * b + (a - b) ^ 2", "≤", "by gcongr; positivity"),
         ("a ^ 2 + b ^ 2", "=", "by ring")]


def ev(s, a, b):
    return eval(s.replace("^", "**"), {"a": a, "b": b})


def compose(r, s):
    return "=" if r == s == "=" else "≤"


rel = "="
for _, r, _ in STEPS[1:]:
    rel = compose(rel, r)
assert rel == "≤"
grid = [Fraction(n, 3) for n in range(-6, 7)]
for a, b in product(grid, grid):
    for (s0, _, _), (s1, r, _) in zip(STEPS, STEPS[1:]):
        x, y = ev(s0, a, b), ev(s1, a, b)
        assert x == y if r == "=" else x <= y

ALT = ("A calc chain set out as four terms down the page: 2 * a * b, then = 2 * a * b + 0 by ring, then "
       "≤ 2 * a * b + (a - b) ^ 2 by gcongr; positivity, then = a ^ 2 + b ^ 2 by ring. A brace on the right "
       "joins the three steps, and the result 2 * a * b ≤ a ^ 2 + b ^ 2 is in the accent colour: one ≤ step among "
       "equalities makes the whole chain a ≤.")


@figure("f4-tac-calc-chain", size=(FULL, 1.75), alt=ALT)
def calc_chain(c):
    y0, dy = 1.55, 0.4
    for i, (s, r, why) in enumerate(STEPS):
        y = y0 - dy * i
        if r is None:
            c.text((0.45, y), tt("calc"), pos="right", size="footnotesize", color="muted")
        else:
            c.text((0.95, y), tt(r), size="footnotesize")
        c.text((1.15, y), tt(s), pos="right", size="footnotesize")
        if why:
            c.text((3.7, y), tt(":= " + why), pos="right", size="scriptsize", color="muted")
    c.brace((5.6, y0 + 0.1), (5.6, y0 - dy * 3 - 0.1), color="ink")
    box(c, 5.95, 0.95, 0.5, "≤", accent=True)
    c.text((3.1, 0.05), tt("2 * a * b ≤ a ^ 2 + b ^ 2"), size="footnotesize", color="accent")
