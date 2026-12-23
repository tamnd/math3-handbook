"""N20, Chapter 5, fig:mdns-tangent. Blow-ups of a curve with a corner, and blow-ups of the Cantor measure at 0.

The program computes both magnified pictures from the curve with the factor 8, and it checks that they are close to a line and to
two rays. It checks that the first and the third picture of the Cantor set agree on [0, 1] and that the second is different.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R, K = 0.12, 5.5          # the radius of the small circles, and the factor of the glass


def left(t):              # a curve that ends at the corner (0, 0) for t = 0
    return -t, 0.75 * t - 0.42 * t * t


def right(t):
    return t, 0.95 * t - 0.5 * t * t


def glass(p, center):
    out = []
    for f in (left, right):
        pts = [f(t) for t in np.linspace(0, 1.5, 3001)]
        pts = [((x - p[0]) * K, (y - p[1]) * K) for x, y in pts if math.hypot(x - p[0], y - p[1]) <= R]
        if len(pts) > 1:
            out.append(np.array(pts[::12] + pts[-1:]) + np.array(center))
    return out


P = left(0.95)
assert len(glass(P, (0, 0))) == 1 and len(glass((0, 0), (0, 0))) == 2
line = glass(P, (0, 0))[0]
d = line[-1] - line[0]
assert max(abs(d[0] * (z - line[0])[1] - d[1] * (z - line[0])[0]) for z in line) / np.linalg.norm(d) < 0.03
for part, slope in zip(glass((0, 0), (0, 0)), (-0.75, 0.95)):
    assert max(abs(y - slope * x) for x, y in part) < 0.04


def cantor(k, size):      # the intervals of the step k, for the set with the diameter size
    a = [0.0]
    for _ in range(k):
        a = [x / 3 for x in a] + [(x + 2) / 3 for x in a]
    return [(size * x, size * x + size * 3.0 ** -k) for x in sorted(a)]


ROWS = [("r = 1", cantor(4, 1)), (r"r = \tfrac12", cantor(5, 2)), (r"r = \tfrac13", cantor(5, 3))]
first, third = ROWS[0][1], [i for i in ROWS[2][1] if i[1] <= 1 + 1e-9]
assert len(first) == len(third) and all(abs(a - b) < 1e-9 for i, j in zip(first, third) for a, b in zip(i, j))
assert not any(abs(a - 1 / 3) < 0.02 for i in ROWS[1][1] for a in i)
ALT = ("Two panels. (a) A curve with a corner. Small circles mark a smooth point and the corner, and lines lead to two large circles. "
       "The first large circle shows a straight line, the second shows two rays from the center. (b) Three rows of small "
       "bars on the axis from 0 to 3: the Cantor set with the factor 1, 2 and 3. The first and the third row agree up to 1.")


@figure("n20-mdns-tangent", size=(FULL * 0.98, 2.2), panels=2, share=False, ratios=[1, 1.25], alt=ALT)
def draw(one, two):
    for f in (left, right):
        one.path([f(t) for t in np.linspace(0, 1.45, 60)], color="accent", width=1.3)
    big = K * R
    for p, center in ((P, (-0.95, 1.55)), ((0, 0), (0.75, 1.55))):
        u = np.array(center) - np.array(p)
        n = np.array([-u[1], u[0]]) / np.linalg.norm(u)
        for s in (-1, 1):
            one.segment(np.array(p) + s * R * n, np.array(center) + s * big * n, color="muted", width=0.45)
        one.region([(center[0] + big * math.cos(a), center[1] + big * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 90)],
                   color="light", k=0.75)
        one.circle(p, R, color="ink", width=0.7)
        one.circle(center, big, color="ink", width=0.9)
        for part in glass(p, center):
            one.path(part, color="accent", width=1.5)
        one.point(center, r=1.6)
    two.aspect = "auto"
    two.view(-0.5, 3.15, -0.62, 3.0)
    two.segment((1, -0.1), (1, 2.6), color="muted", width=0.5, dash="dashed")
    for k, (name, parts) in enumerate(ROWS):
        y = 2.2 - k
        two.segment((0, y), (3, y), color="light", width=0.6)
        for a, b in parts:
            two.region([(a, y), (b, y), (b, y + 0.28), (a, y + 0.28)], color="accent", k=0.0)
        two.label((0, y + 0.14), name, pos="left", gap=5)
    for x in (0, 1, 2, 3):
        two.tick((x, 0.2), (0, 1))
        two.label((x, 0.2), str(x), pos="below", size="footnotesize", gap=3)
