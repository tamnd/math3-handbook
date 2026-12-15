"""F4, Chapter 8, fig:sfq-rationals. Pairs of integers on lines through the origin, one rational each.

A pair (a, b) of integers with b ≠ 0 is drawn as the point with first coordinate b and second coordinate a. Two
pairs are related when a d = c b, that is, when the two points lie on one line through the origin. The figure shows
the points with |a| ≤ 4 and 1 ≤ |b| ≤ 4, and the lines of 1/2, 2 and -1. The vertical axis b = 0 holds no pair.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow", "α": r"\alpha", "β": r"\beta", "≤": r"\le",
       "≠": r"\ne", "⊆": r"\subseteq", "·": r"\cdot", "∩": r"\cap", "∪": r"\cup", "∈": r"\in", "¬": r"\neg",
       "∧": r"\wedge", "∨": r"\vee", "⁻": r"^{-", "¹": r"1}", "≃": r"\simeq", "↥": r"\uparrow", "≈": r"\approx",
       "⟦": r"[\![", "⟧": r"]\!]", "∑": r"\sum", "⟨": r"\langle", "⟩": r"\rangle", "×": r"\times",
       "₁": r"_1", "₂": r"_2"}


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
    return r"\texttt{" + "".join(out).replace("$$", "") + "}"


def box(c, x, y, w, h, accent=False, fill=None):
    """A rounded box of width w and height h centred at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=fill if fill else (tint("accent", 0.88) if accent else tint("muted", 0.92)))


LINES = {Fraction(1, 2): "accent", Fraction(2): "ink", Fraction(-1): "ink"}
ALT = ("A grid of dots for the pairs a over b with a from minus 4 to 4 and b from minus 4 to 4, b not zero; the "
       "horizontal axis is b and the vertical axis is a. Three lines through the origin: a equals b over 2 in colour, "
       "through 1 over 2, 2 over 4, minus 1 over minus 2 and minus 2 over minus 4; a equals 2 b; and a equals minus b. "
       "The dots on each line are filled. The vertical axis is dashed: b equals 0 is not allowed.")


@figure("f4-sfq-rationals", size=(FULL * 0.6, 2.8), alt=ALT)
def rationals(c):
    c.view(-4.9, 4.9, -4.9, 4.9)
    c.segment((-4.6, 0), (4.6, 0), color="muted", width=0.5, arrow="->")
    c.segment((0, -4.6), (0, 4.6), color="muted", width=0.5, dash="dashed")
    c.text((4.75, -0.35), "$b$", size="scriptsize")
    c.text((0.35, 4.75), "$a$", size="scriptsize")
    for q, col in LINES.items():
        c.line((0, 0), (float(q.denominator), float(q.numerator)), color=col, width=0.9 if col == "accent" else 0.5)
    for b in range(-4, 5):
        if b == 0:
            continue
        for a in range(-4, 5):
            q = Fraction(a, b)
            on = q in LINES
            c.point((b, a), r=1.4 if on else 0.9, color=LINES[q] if on else "muted", hollow=not on)
    c.text((4.3, 2.65), "$\\tfrac12$", size="scriptsize", color="accent")
    c.text((2.65, 4.5), "$2$", size="scriptsize")
    c.text((4.5, -3.95), "$-1$", size="scriptsize")
