"""F8 Chapter 13, fig:omin-opening. The set where x^3 - x > 0 and the zeros of sin x.

The program checks that x^3 - x is positive exactly on (-1, 0) and (1, oo) at points of a grid, and that the zeros
of the sine between -7 and 7 are k pi for k = -2, ..., 2.
"""

import math

from mhb.figlib import FULL, figure


def p(x):
    return x ** 3 - x


for k in range(-300, 301):
    x = k / 100
    assert (p(x) > 0) == (-1 < x < 0 or x > 1)
ZEROS = [k * math.pi for k in range(-3, 4) if abs(k * math.pi) < 7]
assert len(ZEROS) == 5 and all(abs(math.sin(z)) < 1e-12 for z in ZEROS)

ALT = ("Two graphs side by side. Left: the graph of x cubed minus x, which crosses the axis at -1, 0 and 1. On the "
       "axis the part from -1 to 0 and the part to the right of 1 are thick and in color, with empty circles at the "
       "ends. Right: the graph of the sine from -7 to 7 with five marked zeros on the axis.")

SX, SY = 1.35, 1.15          # scales of the left graph
OX = 8.2                     # the place of the origin of the right graph
RX = 0.52


@figure("f8-omin-opening", size=(FULL * 0.95, 2.2), aspect="auto", alt=ALT)
def opening(c):
    c.arrow((-1.7 * SX, 0), (1.85 * SX, 0), color="muted", width=0.5)
    c.arrow((0, -1.7), (0, 1.8), color="muted", width=0.5)
    c.curve([(SX * k / 100, SY * p(k / 100)) for k in range(-155, 156)
             if abs(SY * p(k / 100)) < 1.65], color="ink", width=1.0)
    for a, b in ((-1, 0), (1, 1.75)):
        c.segment((a * SX, 0), (b * SX, 0), color="accent", width=2.4)
    for a in (-1, 0, 1):
        c.point((a * SX, 0), r=2.2, hollow=True, color="accent")
    c.label((-SX, 0), "-1", pos="below left", size="footnotesize", gap=4)
    c.label((SX, 0), "1", pos="below right", size="footnotesize", gap=4)
    c.label((0, 0), "0", pos="below left", size="footnotesize", gap=4)
    c.label((-1.25, 1.5), "x^3 - x", pos="center", size="footnotesize")
    c.arrow((OX - 7.6 * RX, 0), (OX + 7.9 * RX, 0), color="muted", width=0.5)
    c.arrow((OX, -1.7), (OX, 1.8), color="muted", width=0.5)
    c.curve([(OX + RX * k / 20, math.sin(k / 20)) for k in range(-140, 141)], color="ink", width=1.0)
    names = {-2: r"-2\pi", -1: r"-\pi", 0: "0", 1: r"\pi", 2: r"2\pi"}
    for k, t in names.items():
        q = (OX + RX * k * math.pi, 0)
        c.point(q, r=2.2, color="accent")
        c.label(q, t, pos={-2: "below right", -1: "below left", 0: "below right", 1: "below left",
                           2: "below right"}[k], size="footnotesize", gap=4)
    c.label((OX - 1.3, 1.5), r"\sin x", pos="center", size="footnotesize")
