"""N5, Chapter 3, fig:cint-opening.

The figure eight gamma(t) = 1.5 sin t + (i/2) sin 2t, 0 <= t <= 2 pi, and three points a_1 = -0.75, a_2 = 0.75 and
a_3 = 1 + i. The curve runs once around a_1 counterclockwise and once around a_2 clockwise, and not around a_3.

The method: the program computes (1/2 pi i) times the integral of dz/(z - a_k) by the sum of the turning angles of
a polygon with 4000 corners on the curve, and checks the values 1, -1 and 0.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 4000
TS = [2 * math.pi * k / N for k in range(N)]
G = [complex(1.5 * math.sin(t), 0.5 * math.sin(2 * t)) for t in TS]
PTS = {"a_1": complex(-0.75, 0), "a_2": complex(0.75, 0), "a_3": complex(1, 1)}


def index(a):
    s = sum(cmath.phase((G[(k + 1) % N] - a) / (G[k] - a)) for k in range(N))
    return s / (2 * math.pi)


IND = {k: index(a) for k, a in PTS.items()}
assert abs(IND["a_1"] - 1) < 1e-9 and abs(IND["a_2"] + 1) < 1e-9 and abs(IND["a_3"]) < 1e-9
ALT = ("A figure-eight curve centred at the origin, with a left loop and a right loop, each about 1.5 wide. Arrows "
       "show that the left loop runs counterclockwise and the right loop clockwise. The point a_1 inside the left "
       "loop is marked n = 1, the point a_2 inside the right loop n = -1, and the point a_3 above and to the right, "
       "outside the curve, n = 0.")


@figure("n5-cint-opening", size=(FULL * 0.62, 1.7), aspect="equal", alt=ALT)
def opening(c):
    c.view(-1.8, 1.8, -0.75, 1.25)
    c.curve([(z.real, z.imag) for z in G] + [(G[0].real, G[0].imag)])
    for t in (math.pi / 4 + 0.15, 5 * math.pi / 4 + 0.15):
        p = complex(1.5 * math.sin(t), 0.5 * math.sin(2 * t))
        d = complex(1.5 * math.cos(t), math.cos(2 * t))
        d = 0.18 * d / abs(d)
        c.arrow((p.real, p.imag), ((p + d).real, (p + d).imag), color="accent")
    lab = {"a_1": "n = 1", "a_2": "n = -1", "a_3": "n = 0"}
    for k, a in PTS.items():
        c.point((a.real, a.imag), k, pos="below")
        c.label((a.real, a.imag), lab[k], pos="above", size="footnotesize")
