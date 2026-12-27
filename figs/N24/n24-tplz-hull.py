"""N24, Chapter 10, fig:tplz-hull. The curve a(T) for a(z) = z + z^4/4, its inside and its convex hull.

The derivative 1 + z^3 has no zero in the open disc, and Re a' > 0 there. So a is one-to-one on the disc, and the image of
the closed disc is the curve with its inside. The hull is computed from 3000 points of the curve. The program checks
that -1 is in the hull and that |a(z) + 1| has a positive least value on a grid of the closed disc.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def a(z):
    return z + z ** 4 / 4


def hull(pts):
    def half(ps):
        out = []
        for p in ps:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    ps = sorted(pts)
    return half(ps) + half(ps[::-1])


CURVE = [a(cmath.exp(2j * math.pi * k / 3000)) for k in range(3000)]
CURVE = [(w.real, w.imag) for w in CURVE]
HULL = hull(CURVE)
_cross = [(q[0] - p[0]) * (0 - p[1]) - (q[1] - p[1]) * (-1 - p[0]) for p, q in zip(HULL, HULL[1:] + HULL[:1])]
assert min(_cross) > 0
assert min(abs(a(cmath.rect(r / 40, 2 * math.pi * k / 240)) + 1) for r in range(41) for k in range(240)) > 0.14
assert abs(a(-1) + 0.75) < 1e-12
assert abs(a(cmath.exp(0.8j * math.pi)).real + 1.01127) < 5e-6

ALT = ("A closed curve in the complex plane with three inward cusps, one of them at -0.75 on the real axis. The inside of "
       "the curve is filled with a darker tint. Between the curve and its convex hull are three light parts, one at each "
       "cusp. A dot at -1 lies in the light part at the left.")


@figure("n24-tplz-hull", size=(FULL * 0.6, 2.7), alt=ALT)
def picture(c):
    c.region(HULL, color="series2", k=0.8)
    c.region(CURVE[::5], color="series1", k=0.68)
    c.axes(-1.4, 1.5, -1.4, 1.4, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1], yticks=[1],
           over=0.2, zero="0")
    c.polyline(HULL + HULL[:1], color="series2", width=0.5, dash="dashed")
    c.polyline(CURVE[::5] + CURVE[:1], color="series1", width=1.2)
    c.point((-1, 0), color="ink", r=1.8)
    c.label((-1, 0), "-1", pos="above left", size="scriptsize", gap=3)
    c.label((0.45, -0.32), r"a(\mathbb{D})", pos="center", size="footnotesize")
