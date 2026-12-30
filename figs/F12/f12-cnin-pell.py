"""F12, Chapter 5, fig:cnin-pell. Brahmagupta's example N = 92 (Colebrooke 1817, p. 364): the triples (x, y, k) with
x^2 - 92 y^2 = k on his way from (10, 1, 8) to (1151, 120, 1). Each triple is a dot at log10 y across and at
log10 |x/y - sqrt(92)| up. The three slanted lines are |k| / (2 sqrt(92) y^2) for k = 1, 8 and 64; a dot with x/y close
to sqrt(92) lies close to the line of its k. Division by 8 keeps the ratio x/y, so it moves a dot to the left on a
level line, from the line of 64 to the line of 1. The program checks each triple in exact fractions and checks that
each dot lies within 0.01 of the line of its k."""
import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

N = 92
R = math.sqrt(N)
TRIPLES = [(F(10), F(1), 8), (F(192), F(20), 64), (F(24), F(5, 2), 1), (F(1151), F(120), 1)]
for x, y, k in TRIPLES:
    assert x * x - N * y * y == k


def comp(a, b):
    """Brahmagupta's composition of two triples."""
    (x1, y1, k1), (x2, y2, k2) = a, b
    return (x1 * x2 + N * y1 * y2, x1 * y2 + x2 * y1, k1 * k2)


assert comp(TRIPLES[0], TRIPLES[0]) == TRIPLES[1]
assert (TRIPLES[1][0] / 8, TRIPLES[1][1] / 8, TRIPLES[1][2] // 64) == TRIPLES[2]
assert comp(TRIPLES[2], TRIPLES[2]) == TRIPLES[3]


def line(k, u):
    return math.log10(k / (2 * R)) - 2 * u


DOTS = []
for x, y, k in TRIPLES:
    u = math.log10(float(y))
    v = math.log10(abs(float(x / y) - R))
    assert abs(v - line(k, u)) < 0.01
    DOTS.append((u, v, x, y, k))

ALT = ("A plot with log10 y across, from -0.2 to 2.6, and log10 of the distance from x/y to the square root of 92 up, "
       "from -6.5 to 0.5. Three parallel lines of slope -2 are marked k = 64, k = 8 and k = 1, from the top. Four dots: "
       "(10, 1, 8) at about (0, -0.39) on the line k = 8; (192, 20, 64) at about (1.30, -2.08) on the line k = 64; "
       "(24, 5/2, 1) at about (0.40, -2.08) on the line k = 1, joined to the previous dot by a level dotted segment "
       "for the division by 8; and (1151, 120, 1) at about (2.08, -5.44) on the line k = 1.")

LABELS = {8: "(10, 1, 8)", 64: "(192, 20, 64)"}


@figure("f12-cnin-pell", size=(4.25, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-0.2, 2.6, -6.5, 0.5, xlabel=r"\log_{10} y", ylabel=r"\log_{10}|x/y-\sqrt{92}|",
           xticks=[0, 1, 2], yticks=[-6, -4, -2, 0])
    for k in (1, 8, 64):
        u0 = max(-0.2, (math.log10(k / (2 * R)) - 0.5) / 2)
        u1 = min(2.6, (math.log10(k / (2 * R)) + 6.5) / 2)
        c.segment((u0, line(k, u0)), (u1, line(k, u1)), color="muted", width=style.CONSTR)
        c.text((u1, line(k, u1)), f"k = {k}", pos="right", size="footnotesize")
    u64, v64 = DOTS[1][0], DOTS[1][1]
    c.segment((u64, v64), (DOTS[2][0], DOTS[2][1]), color="ink", width=style.CONSTR, dash="dotted")
    for u, v, x, y, k in DOTS:
        c.point((u, v), color="accent")
    c.text((DOTS[0][0] + 0.08, DOTS[0][1]), "(10, 1, 8)", pos="right", size="footnotesize")
    c.text((DOTS[1][0] + 0.08, DOTS[1][1]), "(192, 20, 64)", pos="right", size="footnotesize")
    c.text((DOTS[2][0] + 0.03, DOTS[2][1] - 0.25), "(24, 5/2, 1)", pos="below right", size="footnotesize")
    c.text((DOTS[3][0] - 0.08, DOTS[3][1]), "(1151, 120, 1)", pos="left", size="footnotesize")
