"""G7, Chapter 1, fig:avar-cusp. The bijection t -> (t^2, t^3) from the line to the curve y^2 = x^3.

The program checks with exact fractions that the seven points lie on the curve, that they are different, and that
t = y/x gives back the value of t away from the origin.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

TS = [F(k, 2) for k in range(-3, 4)]
IM = {t: (t * t, t ** 3) for t in TS}
assert len(set(IM.values())) == len(TS)
for t, (x, y) in IM.items():
    assert y * y == x ** 3 and (t == 0 or y / x == t)

ALT = ("Left: a vertical line with dots at t = -3/2, -1, -1/2, 0, 1/2, 1 and 3/2. An arrow, labelled phi, leads to the "
       "right: the curve y^2 = x^3, with an upper and a lower arm that meet in a sharp point at the origin. Seven dots on "
       "the curve carry the same seven values of t.")

NAME = {t: ("0" if t == 0 else str(int(t)) if t.denominator == 1 else
            ("-" if t < 0 else "") + r"\tfrac{%d}{2}" % abs(t.numerator)) for t in TS}
X0 = 2.0


@figure("g7-avar-cusp", size=(FULL * 0.85, 2.5), alt=ALT)
def cusp(c):
    s = 0.42
    c.segment((0, -1.75), (0, 1.75), color="accent", width=1.0)
    c.curve([(X0 + u * u, s * u ** 3) for u in (-1.6 + 3.2 * i / 200 for i in range(201))], color="accent")
    for t in TS:
        x, y = float(IM[t][0]), float(IM[t][1])
        c.point((0, float(t)), NAME[t], pos="left", color="ink", size="footnotesize")
        c.point((X0 + x, s * y), NAME[t], pos="left" if t == 0 else "above" if t > 0 else "below", color="ink",
                size="footnotesize")
    c.arrow((0.45, 0), (1.35, 0), color="ink", width=0.7)
    c.label((0.9, 0), r"\varphi", pos="above", size="footnotesize")
    c.label((0, 1.75), r"\mathbb{A}^1", pos="above", size="footnotesize")
    c.label((X0 + 2.56, s * 4.096), "y^2 = x^3", pos="right", size="footnotesize")
