"""N5, Chapter 6, fig:res-keyhole.

The keyhole contour with eps = 0.35, R = 2 and a gap of width 2 delta = 0.16 around the cut [0, infinity), and the
pole -1 of z^{a-1}/(1 + z). On the upper edge z^{a-1} is close to x^{a-1}, and on the lower edge it is close to
x^{a-1} e^{2 pi i a}.

The method: the program builds the keyhole polygon, checks that its index is 1 at the pole -1 and 0 at the branch
point 0, and checks the jump of the branch with arguments in (0, 2 pi) across the cut for a = 1/3.
"""

import cmath
import math

from mhb.figlib import FULL, figure

EPS, R, DELTA = 0.35, 2.0, 0.08


def keyhole(m=1500):
    a2, a1 = math.asin(DELTA / R), math.asin(DELTA / EPS)
    out = [R * cmath.exp(1j * (a2 + (2 * math.pi - 2 * a2) * k / m)) for k in range(m + 1)]
    inn = [EPS * cmath.exp(1j * (2 * math.pi - a1 - (2 * math.pi - 2 * a1) * k / m)) for k in range(m + 1)]
    return out + inn


K = keyhole()


def index(a):
    n = len(K)
    return sum(cmath.phase((K[(k + 1) % n] - a) / (K[k] - a)) for k in range(n)) / (2 * math.pi)


assert abs(index(-1) - 1) < 1e-9 and abs(index(0)) < 1e-9 and abs(2 * DELTA - 0.16) < 1e-12


def power(z, a):
    t = cmath.phase(z) % (2 * math.pi)
    return abs(z) ** (a - 1) * cmath.exp(1j * (a - 1) * t)


a, x = 1 / 3, 1.2
up, down = power(complex(x, 1e-9), a), power(complex(x, -1e-9), a)
assert abs(up - x ** (a - 1)) < 1e-6 and abs(down - x ** (a - 1) * cmath.exp(2j * math.pi * a)) < 1e-6

ALT = ("A shaded disc of radius 2 with a small disc of radius 0.35 and a thin slit along the positive real axis "
       "removed. The boundary runs counterclockwise around the large circle, left along the lower edge of the slit, "
       "clockwise around the small circle and right along the upper edge. A filled point marks the pole -1, and a "
       "dashed line marks the cut.")


@figure("n5-res-keyhole", size=(FULL * 0.5, 2.1), aspect="equal", alt=ALT)
def keyhole_fig(c):
    c.view(-2.3, 2.6, -2.25, 2.25)
    pts = [(z.real, z.imag) for z in K]
    c.region(pts, color="accent", k=0.85)
    c.curve(pts + [pts[0]], color="accent")
    c.segment((0, 0), (2.45, 0), color="muted", dash="dashed")
    c.arrow((R * math.cos(1.0), R * math.sin(1.0)), (R * math.cos(1.2), R * math.sin(1.2)), color="accent")
    c.arrow((EPS * math.cos(1.9), EPS * math.sin(1.9)), (EPS * math.cos(1.3), EPS * math.sin(1.3)), color="accent")
    c.arrow((0.9, DELTA), (1.3, DELTA), color="accent")
    c.arrow((1.3, -DELTA), (0.9, -DELTA), color="accent")
    c.point((-1, 0), label="-1", pos="below")
    c.point((0, 0), hollow=True)
    c.label((0, 0), "0", pos="left", size="footnotesize")
    c.label((1.1, DELTA), "x^{a-1}", pos="above", size="footnotesize")
    c.label((1.1, -DELTA), "x^{a-1} e^{2\\pi i a}", pos="below", size="footnotesize")
