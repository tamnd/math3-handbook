"""S11, Chapter 1, fig:let-opening. The trick "think of a number" as a row of panels. Panel k shows the expression of step k,
a n + b, as a boxes and b unit squares; the boxes and squares are computed from (a, b), and each step is checked
against the step before it (double, add 6, halve, take away n)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

STEPS = [("think of $n$", 1, 0, 0), ("double", 2, 0, 0), ("add $6$", 2, 6, 0), ("halve", 1, 3, 0),
         ("take away $n$", 1, 3, 1)]


def check():
    (a, b) = (1, 0)
    for f, (na, nb) in zip([lambda a, b: (2 * a, 2 * b), lambda a, b: (a, b + 6), lambda a, b: (a / 2, b / 2),
                            lambda a, b: (a - 1, b)], [(2, 0), (2, 6), (1, 3), (0, 3)]):
        a, b = f(a, b)
        assert (a, b) == (na, nb)


def panel(a, b, crossed):
    """Boxes in the lower row, unit squares above them in rows of 3, centred in a panel of width PW."""
    out = ""
    total = a * XW + (a - 1) * 0.12
    x = (PW - total) / 2
    for k in range(a):
        out += xbox(x + XW / 2, 0, "n", crossed=k < crossed)
        x += XW + 0.12
    for k in range(b):
        r, c = divmod(k, 3)
        out += unit(PW / 2 + (c - 1) * (UW + 0.1), XH + 0.15 + r * (UW + 0.1))
    out += text(PW / 2, 2.05, f"${lin(a - crossed, b, 'n')}$")
    return out


PW = 1.6


ALT = ("Five panels joined by arrows. (a), think of n: one box n. (b), double: two boxes, 2n. (c), add 6: two "
       "boxes and 6 small squares, 2n plus 6. (d), halve: one box and 3 squares, n plus 3. (e), take away n: the "
       "box is crossed out and 3 squares are left, 3.")


@figure("s11-let-opening", alt=ALT)
def tikz(_canvas) -> str:
    check()
    items = [(panel(a, b, cr), PW, words) for words, a, b, cr in STEPS]
    out = panels(items, gap=0.55, ycap=-0.2)
    for k in range(len(STEPS) - 1):
        x = (k + 1) * PW + k * 0.55
        out += f"\\draw[muted, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({x + 0.05:.3f},0.6) -- ({x + 0.5:.3f},0.6);\n"
    return out
