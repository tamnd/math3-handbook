"""G16, Chapter 7, fig:delz-fan. A trapezoid with its inward normals, its fan, and a longer trapezoid.

The program asserts that both trapezoids have the same primitive normals, that the normals at each corner are a basis
of the integer lattice, and that each direction lies in exactly one open sector of the fan or on one of its rays.
"""

import math

import numpy as np

from mhb.figlib import figure, style

NU = [(0, 1), (-1, 0), (-1, -1), (1, 0)]
COLORS = ("series2", "series4", "series5", "series3")
trapezoid = lambda a, b: [(0.0, 0.0), (b, 0.0), (b, a), (0.0, a + b)]
SHORT, LONG = trapezoid(0.8, 1.2), trapezoid(1.9, 1.2)
for poly in (SHORT, LONG):
    for p, q, nu in zip(poly, poly[1:] + poly[:1], NU):
        side = np.subtract(q, p)
        assert abs(side @ nu) < 1e-12 and side[0] * nu[1] - side[1] * nu[0] > 0
for u, v in zip(NU, NU[1:] + NU[:1]):
    assert u[0] * v[1] - u[1] * v[0] == 1
ANGLES = [math.degrees(math.atan2(y, x)) % 360 for x, y in NU]
START = ANGLES[0]
TURNS = [(w - START) % 360 for w in ANGLES] + [360.0]
assert TURNS == sorted(TURNS) and len(set(TURNS)) == 5

ALT = ("Three panels. On the left a shaded trapezoid whose upper side falls to the right, with four colored arrows "
       "from the middles of its sides into it. In the middle four rays from a black dot, up, to the left, to the "
       "lower left and to the right, in the same colors, with the labels nu 1 to nu 4 and four shaded sectors "
       "between them. On the right a longer trapezoid with the same four arrows.")


@figure("g16-delz-fan", size=(5.2, 2.6), panels=3, alt=ALT)
def draw(a, b, c):
    for p, poly in ((a, SHORT), (c, LONG)):
        p.region(poly, color="series1", k=0.84)
        p.path(poly, color="series1", width=1.4, closed=True)
        for u, v, nu, col in zip(poly, poly[1:] + poly[:1], NU, COLORS):
            m = np.add(u, v) / 2
            p.arrow(m, m + 0.27 * np.array(nu), color=col, width=1.3)
    mid, r = np.array([0.6, 1.55]), 1.15
    for i in range(4):
        w = np.radians(np.linspace(START + TURNS[i], START + TURNS[i + 1], 40))
        rim = mid + r * np.stack([np.cos(w), np.sin(w)], axis=-1)
        b.region(np.concatenate([[mid], rim]), color="series1", k=0.88 if i % 2 else 0.74)
    for i, (nu, col) in enumerate(zip(NU, COLORS)):
        tip = mid + 1.25 * r * np.array(nu) / math.hypot(*nu)
        b.path([mid, tip], color=col, width=1.4, arrow="->")
        b.label(tip, r"\nu_%d" % (i + 1), pos=("right", "above", "below", "above")[i], size="footnotesize", color=col)
    b.point(mid, color="ink", r=2.2)
    a.view(-0.4, 1.6, -0.1, 3.2)
    b.view(-1.0, 2.2, -0.1, 3.2)
    c.view(-0.4, 1.6, -0.1, 3.2)
    a.caption = "a trapezoid"
    b.caption = "the fan"
    c.caption = "a longer one"
