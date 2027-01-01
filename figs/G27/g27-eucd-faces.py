"""G27, Chapter 6, fig:eucd-faces. The map f of the proof of thm:eucd-faces on the square.

The square I^2 is drawn as [0, 3] x [0, 3], with the partitions of fig:eucd-opening: L_1 is the curve
x = a(y) and L_2 is the curve y = b(x). U_1 is the part left of L_1, W_1 the part right of it, U_2 the part below
L_2 and W_2 the part above it. For a point x of a 7 x 7 grid, v_1(x) = +d(x, L_1) on U_1 and -d(x, L_1) on W_1,
and v_2(x) = +d(x, L_2) on U_2 and -d(x, L_2) on W_2, with the distances taken to the sampled curves. The arrow
goes from x to x + 0.4 v(x). The program checks that f(x) = x + v(x) stays in the square, as Step 3 of the proof
says, and that the labels keep away from the curves and the arrows.
"""

import math

from mhb.figlib import FULL, figure

S = 3.0
N = 600
SCALE = 0.4


def a(y):
    return 1.5 + 0.35 * math.sin(2.1 * y) + 0.15 * math.sin(5 * y)


def b(x):
    return 1.35 + 0.3 * math.sin(2.4 * x + 0.5)


YS = [S * k / N for k in range(N + 1)]
L1 = [(a(y), y) for y in YS]
L2 = [(x, b(x)) for x in YS]

lo, hi = 0.5, 2.5
for _ in range(60):
    mid = (lo + hi) / 2
    if mid - a(b(mid)) < 0:
        lo = mid
    else:
        hi = mid
P = ((lo + hi) / 2, b((lo + hi) / 2))


def dist(curve, q):
    return min(math.hypot(q[0] - u, q[1] - v) for u, v in curve)


GRID = [((i + 0.5) * S / 7, (j + 0.5) * S / 7) for i in range(7) for j in range(7)]
ARROWS = []
for q in GRID:
    v1 = dist(L1, q) if q[0] < a(q[1]) else -dist(L1, q)
    v2 = dist(L2, q) if q[1] < b(q[0]) else -dist(L2, q)
    fq = (q[0] + v1, q[1] + v2)
    assert -1e-9 <= fq[0] <= S + 1e-9 and -1e-9 <= fq[1] <= S + 1e-9
    ARROWS.append((q, (q[0] + SCALE * v1, q[1] + SCALE * v2)))
LONG = [(p, q) for p, q in ARROWS if math.hypot(q[0] - p[0], q[1] - p[1]) > 0.06]


def seg_dist(q, p0, p1):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    t = max(0.0, min(1.0, ((q[0] - p0[0]) * dx + (q[1] - p0[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(q[0] - p0[0] - t * dx, q[1] - p0[1] - t * dy)


def clearance(q):
    return min([dist(L1, q), dist(L2, q)] + [seg_dist(q, p0, p1) for p0, p1 in LONG]
               + [math.hypot(p0[0] - q[0], p0[1] - q[1]) for p0, _ in ARROWS])


# the label of p goes in the direction, out of 16 at distance 0.2, with the most room
PLABEL = max([(P[0] + 0.2 * math.cos(math.pi * k / 8), P[1] + 0.2 * math.sin(math.pi * k / 8)) for k in range(16)],
             key=clearance)
assert clearance(PLABEL) > 0.09

ALT = ("A square with two wavy curves: L_1 from the bottom to the top and L_2 from the left to the right, meeting "
       "at a point p. A grid of short arrows shows the map f: left of L_1 the arrows point right, right of L_1 "
       "they point left, below L_2 they point up and above L_2 they point down, so each arrow points towards the "
       "curves. The arrows near p are very short.")


@figure("g27-eucd-faces", size=(FULL * 0.75, 2.7), panels=1, alt=ALT)
def plot(c):
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=0.8)
    c.curve(L1, color="accent", width=1.4)
    c.curve(L2, color="accent", width=1.4)
    for p0, _ in ARROWS:
        c.scatter([p0], color="muted", r=0.8)
    for p0, p1 in LONG:
        c.arrow(p0, p1, color="ink", width=0.6)
    c.point(P, color="ink", r=2.0)
    c.label(PLABEL, "p", pos="center")
    c.label((a(S), S), "L_1", pos="above", color="accent")
    c.label((S, b(S)), "L_2", pos="right", color="accent")
    c.view(-0.3, S + 0.5, -0.2, S + 0.35)
