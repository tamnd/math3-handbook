"""G17, Chapter 4, fig:hypg-density.

One bar for each theorem on random groups of density d with m >= 2 generators. The statements and the bounds are those of
the survey of Ollivier (2005), Section I, and of the papers of Zuk and Kotowski. The bars are drawn to one scale from
d = 0 to d = 1. Below the last bar is the axis. The unit of the drawing is one centimetre.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

LEFT, LONG, STEP = 6.0, 6.3, 0.62
BARS = [
    ("pieces shorter than $1/6$ of a relator", F(0), F(1, 12), r"\frac{1}{12}"),
    ("the relators give a Dehn presentation", F(0), F(1, 5), r"\frac{1}{5}"),
    ("property (T)", F(1, 3), F(1), r"\frac{1}{3}"),
    ("infinite, hyperbolic, without torsion", F(0), F(1, 2), r"\frac{1}{2}"),
    ("one or two elements", F(1, 2), F(1), r"\frac{1}{2}"),
]
assert all(0 <= p < q <= 1 for _, p, q, _ in BARS)
ALT = ("Five rows with a bar over a line from 0 to 1. Short pieces: from 0 to 1/12. Dehn presentation: from 0 to 1/5. "
       "Property (T): from 1/3 to 1. Infinite, hyperbolic, without torsion: from 0 to 1/2. One or two elements: from "
       "1/2 to 1.")


@figure("g17-hypg-density", size=(FULL, 2.0), alt=ALT)
def density(a):
    a.view(0, 13.05, -0.75, len(BARS) * STEP + 0.05)
    a.path([(LEFT + LONG / 2, 0), (LEFT + LONG / 2, len(BARS) * STEP)], color="muted", width=0.6, dash="dashed")
    for i, (words, p, q, bound) in enumerate(BARS):
        y = (len(BARS) - i - 0.5) * STEP
        a.text((0, y), words, pos="right", size="footnotesize")
        x0, x1 = LEFT + LONG * float(p), LEFT + LONG * float(q)
        a.path([(x0, y - 0.13), (x1, y - 0.13), (x1, y + 0.13), (x0, y + 0.13)], color=None, closed=True, fill="accent")
        a.label((x1, y) if p == 0 else (x0, y), bound, pos="right" if p == 0 else "left", halo=True)
    a.path([(LEFT, 0), (LEFT + LONG + 0.35, 0)], color="ink", width=0.8, arrow="->")
    for x, name in ((0, "0"), (0.5, r"\frac12"), (1, "1")):
        a.tick((LEFT + LONG * x, 0))
        a.label((LEFT + LONG * x, 0), name, pos="below")
    a.label((LEFT + LONG + 0.35, 0), "d", pos="right")
