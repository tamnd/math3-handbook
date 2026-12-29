"""G26, Chapter 8, fig:isym-sequence. The triangle T after 1, 2, 4 and 8 Steiner steps.

The program repeats the function Symmetrize of examples/G26/isoperimetric in Python. The j-th step uses the
direction at the angle j g with g = pi (sqrt 5 - 1) / 2. It checks the numbers of corners, the quotients
L^2 / (4 pi A) and the values of rho in the table of Section 8.4, and that the area stays 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def area(p):
    return 0.5 * sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))


def perimeter(p):
    return sum(math.dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))


def chord(p, u, v, s):
    lo, hi = math.inf, -math.inf
    for i in range(len(p)):
        a, b = np.array(p[i]), np.array(p[(i + 1) % len(p)])
        sa, sb = a @ v - s, b @ v - s
        if abs(sa) < 1e-12:
            lo, hi = min(lo, a @ u), max(hi, a @ u)
        if sa * sb < 0:
            x = a + (b - a) * (sa / (sa - sb))
            lo, hi = min(lo, x @ u), max(hi, x @ u)
    return lo, hi


def symmetrize(p, u):
    u = np.array(u)
    v = np.array([-u[1], u[0]])
    ss = sorted(np.array(c) @ v for c in p)
    upper, lower = [], []
    for i, s in enumerate(ss):
        if i > 0 and s - ss[i - 1] < 1e-12:
            continue
        lo, hi = chord(p, u, v, s)
        h = (hi - lo) / 2
        upper.append(tuple(s * v + h * u))
        if h > 1e-12:
            lower.append(tuple(s * v - h * u))
    q = lower + upper[::-1]
    if area(q) < 0:
        q = q[::-1]
    return q


G = math.pi * (math.sqrt(5) - 1) / 2
SEQ = [[(0.0, 0.0), (2.0, 0.0), (0.0, 1.0)]]
for j in range(1, 9):
    SEQ.append(symmetrize(SEQ[-1], (math.cos(j * G), math.sin(j * G))))
assert np.allclose([area(p) for p in SEQ], 1.0)


def quot(p):
    return perimeter(p) ** 2 / (4 * math.pi * area(p))


def rho(p):
    return max(math.hypot(*c) for c in p)


assert [len(SEQ[k]) for k in (0, 2, 4, 8)] == [3, 6, 18, 258]
assert np.allclose([quot(SEQ[k]) for k in (0, 2, 4, 8)], [2.1817, 1.3678, 1.1162, 1.0251], atol=5e-5)
assert np.allclose([rho(SEQ[k]) for k in (0, 2, 4, 8)], [2.0, 0.9969, 0.7308, 0.6287], atol=5e-5)
SHOW = [SEQ[k] for k in (1, 2, 4, 8)]
EXT = max(max(abs(x), abs(y)) for p in SHOW for x, y in p)
assert EXT < 1.8, EXT
DISC = [(math.cos(2 * math.pi * k / 180) / math.sqrt(math.pi), math.sin(2 * math.pi * k / 180) / math.sqrt(math.pi))
        for k in range(180)]

ALT = ("Four panels with polygons of area 1, each with a dashed circle of area 1 about the origin. After one step "
       "the polygon is a long quadrilateral that lies mostly outside the circle; after two steps a hexagon still far from the circle; after four "
       "steps a rounder polygon; after eight steps a polygon with many corners that almost fills the circle.")


@figure("g26-isym-sequence", size=(FULL, 1.55), panels=4, share=True, alt=ALT)
def sequence(*axes):
    for ax, P, t in zip(axes, SHOW, ("1", "2", "4", "8")):
        ax.view(-EXT - 0.05, EXT + 0.05, -EXT - 0.35, EXT + 0.05)
        ax.region(P, color="accent", k=0.45, edge="ink")
        ax.polygon(DISC, color="ink", dash="dashed", width=0.5)
        ax.point((0.0, 0.0), r=1.0)
        ax.label((0.0, -EXT - 0.22), t, pos="center", size="footnotesize")
