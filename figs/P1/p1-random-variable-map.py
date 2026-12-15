"""P1, Chapter 3, fig:rv-map. A random variable maps outcomes to numbers, and an event is a preimage.

Three tosses of a coin give eight outcomes. The random variable X counts the heads. The set B = [2, 4) of the line
has the preimage {X in B} = {HHT, HTH, THH, HHH}, the outcomes with at least two heads. The program counts the heads
of each outcome and checks that the preimage has four outcomes and probability 1/2.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import WIDE, figure, style, tint

OUT = sorted(("".join(w) for w in product("HT", repeat=3)), key=lambda w: (w.count("H"), w[::-1]))
X = {w: w.count("H") for w in OUT}
PRE = [w for w in OUT if X[w] >= 2]
assert len(OUT) == 8 and len(PRE) == 4 and Fraction(len(PRE), len(OUT)) == Fraction(1, 2)

ALT = ("On the left an oval box Omega with the eight outcomes of three tosses, from TTT at the bottom to HHH at the "
       "top. On the right a vertical number line with the points 0, 1, 2 and 3. An arrow goes from each outcome to its "
       "number of heads. The part of the line from 2 upward is thick and in the accent, marked B; the four outcomes "
       "with two or three heads are shaded and marked as the preimage of B.")

DY = 0.5          # the space between two outcomes
XL = 3.4          # the place of the line
SC = 1.15         # the scale of the line


def ypos(v):
    return 0.1 + SC * v


@figure("p1-random-variable-map", size=(WIDE, 2.9), aspect="equal", alt=ALT)
def rvmap(c):
    ys = {w: k * DY for k, w in enumerate(OUT)}
    lo, hi = min(ys[w] for w in PRE), max(ys[w] for w in PRE)
    c.rounded_rect(-0.5, lo - 0.2, 0.5, hi + 0.2, 0.12, color=None, fill=tint("accent", 0.8), layer=0)
    c.rounded_rect(-0.62, -0.32, 0.62, 7 * DY + 0.32, 0.3, color="ink", width=style.VECTOR)
    c.label((0, 7 * DY + 0.32), r"\Omega", pos="above", gap=3)
    for w in OUT:
        c.text((0, ys[w]), r"\textsf{" + w + "}", pos="center", size="footnotesize")
        c.arrow((0.55, ys[w]), (XL - 0.1, ypos(X[w])), color="muted", width=style.CONSTR)
    c.segment((XL, -0.35), (XL, ypos(3.6)), color="ink", width=style.AXIS, arrow="->")
    c.segment((XL, ypos(2)), (XL, ypos(3.6)), color="accent", width=2.2)
    for v in range(4):
        c.point((XL, ypos(v)), color="accent" if v >= 2 else "ink")
        c.label((XL, ypos(v)), str(v), pos="right", size="footnotesize", gap=5)
    c.label((XL, ypos(3.6)), r"\mathbb{R}", pos="above", gap=3)
    c.label((XL + 0.15, ypos(2.75)), "B", pos="right", color="accent", gap=10)
    c.label((-0.5, (lo + hi) / 2), r"X^{-1}(B)", pos="left", color="accent", gap=6)
    c.label((1.95, ypos(1.95) + 0.05), "X", pos="above", gap=3)
