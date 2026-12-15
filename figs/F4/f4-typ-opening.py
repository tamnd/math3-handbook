"""F4, Chapter 2, fig:typ-opening. Set theory and type theory side by side.

On the left, set theory: the set N drawn as a region with the numbers 0 to 4 in it, and the statement 3 ∈ N, which
is a statement with a proof. On the right, type theory: two judgements, each a term with an arrow to its type. The
term 3 has the type ℕ, and the term h has the type 2 + 2 = 4, a statement. The program checks that 2 + 2 = 4.
"""

import math

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ"}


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
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"

assert 2 + 2 == 4
JUDGEMENTS = [("3", "ℕ", "a number and its type"), ("h", "2 + 2 = 4", "a proof and its statement")]

ALT = ("Two panels. The left panel, set theory, shows an oval labelled N with the dots 0, 1, 2, 3 and 4 in it, and "
       "below it the statement 3 is an element of N. The right panel, type theory, shows two lines. In the first, "
       "the term 3 has an arrow to the box ℕ: a number and its type. In the second, the term h has an arrow to the "
       "box 2 + 2 = 4: a proof and its statement.")


@figure("f4-typ-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    c.text((1.2, 1.75), r"\textbf{set theory}", size="footnotesize")
    c.text((3.9, 1.75), r"\textbf{type theory}", size="footnotesize")
    c.segment((2.55, 0.0), (2.55, 1.8), color="light", width=0.5)
    oval = [(1.2 + 0.95 * math.cos(2 * math.pi * k / 72), 0.95 + 0.5 * math.sin(2 * math.pi * k / 72)) for k in range(72)]
    c.polygon(oval, fill=tint("muted", 0.92), color="ink", width=0.6)
    for i in range(5):
        x = 0.55 + 0.32 * i
        c.point((x, 0.95), color="accent" if i == 3 else "ink")
        c.text((x, 0.82), f"${i}$", size="scriptsize", color="accent" if i == 3 else "ink")
    c.text((2.0, 1.35), r"$\mathbb{N}$", size="footnotesize")
    c.text((1.2, 0.2), r"$3 \in \mathbb{N}$, a statement", size="scriptsize")
    for j, (term, typ, gloss) in enumerate(JUDGEMENTS):
        y = 1.25 - 0.7 * j
        c.rounded_rect(2.8, y - 0.13, 3.25, y + 0.13, 0.04, color="accent", width=0.6, fill=tint("accent", 0.88))
        c.text((3.025, y), tt(term), size="footnotesize")
        c.arrow((3.3, y), (3.85, y), color="ink", width=0.6)
        c.text((3.575, y + 0.12), tt(":"), size="scriptsize", color="muted")
        w = 0.2 + 0.075 * len(typ)
        c.rounded_rect(3.9, y - 0.13, 3.9 + w, y + 0.13, 0.04, color="ink", width=0.6, fill=tint("muted", 0.92))
        c.text((3.9 + w / 2, y), tt(typ), size="footnotesize")
        c.text((3.9, y - 0.25), gloss, pos="right", size="scriptsize", color="muted")
