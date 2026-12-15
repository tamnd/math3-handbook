"""F4, Chapter 8, fig:sfq-zmod. The integers wound onto a circle of five classes.

The integers -5 to 9 lie on a spiral that turns once for each five numbers: the number k sits at the angle
90 - 72 (k mod 5) degrees, at a radius that grows with k. The numbers on one ray have the same remainder mod 5, so
each ray is one class of the quotient of ℤ by congruence mod 5. The class of 2 holds -3, 2 and 7.
"""

import math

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


KS = list(range(-5, 10))
ALT = ("A spiral of dots labelled minus 5 to 9 around a centre, turning once for each five numbers. Five rays from "
       "the centre, labelled with the classes of 0, 1, 2, 3 and 4 mod 5, pass through the dots with that remainder. "
       "The ray of the class of 2, with minus 3, 2 and 7, is in colour.")


def pos(k):
    a = math.radians(90 - 72 * (k % 5))
    r = 0.55 + 0.085 * (k + 5)
    return (r * math.cos(a), r * math.sin(a))


@figure("f4-sfq-zmod", size=(FULL * 0.6, 2.8), alt=ALT)
def zmod(c):
    pts = []
    for t in range(0, 141):
        k = -5 + t / 10
        a = math.radians(90 - 72 * k)
        r = 0.55 + 0.085 * (k + 5)
        pts.append((r * math.cos(a), r * math.sin(a)))
    c.path(pts, color="muted", width=0.5)
    for j in range(5):
        a = math.radians(90 - 72 * j)
        hot = j == 2
        c.segment((0, 0), (1.95 * math.cos(a), 1.95 * math.sin(a)), color="accent" if hot else "muted",
                  width=0.9 if hot else 0.4, dash="solid" if hot else "dashed")
        c.text((2.2 * math.cos(a), 2.2 * math.sin(a)), tt("⟦%d⟧" % j), size="scriptsize",
               color="accent" if hot else "ink")
    for k in KS:
        p = pos(k)
        hot = k % 5 == 2
        c.point(p, r=1.5, color="accent" if hot else "ink")
        a = math.radians(90 - 72 * (k % 5) + 14)
        c.text((p[0] + 0.16 * math.cos(a), p[1] + 0.16 * math.sin(a)), "$%d$" % k, size="tiny",
               color="accent" if hot else "ink")
