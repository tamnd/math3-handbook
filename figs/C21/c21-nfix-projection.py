"""C21, Chapter 3, fig:nfix-projection. Step 3 of the proof of Brouwer's theorem for d = 2.

Here a = 1 and M = d a = 2, so S is the triangle y_1 >= -2, y_2 >= -2, y_1 + y_2 <= 2. The set K is a convex
pentagon in the square [-1, 1]^2, and f(x) = c + R(x - c) / 2 turns K by 100 degrees around its vertex mean c and
halves it. The program checks that K is convex, that K lies in [-1, 1]^2 and so in S, that f maps K into K, that y
lies in S and not in K, and that the point P_K y found from the edges is the nearest point of K to y (no point of a
fine sample of K is nearer).
"""

import math

from mhb.figlib import figure

A, M = 1.0, 2.0
KP = [(-0.85, -0.55), (0.6, -0.85), (0.95, 0.25), (0.2, 0.9), (-0.75, 0.55)]
C = (sum(x for x, _ in KP) / 5, sum(y for _, y in KP) / 5)
Y = (-1.75, 1.45)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def in_k(q, tol=1e-12):
    return all(cross(KP[i], KP[(i + 1) % 5], q) >= -tol for i in range(5))


def in_s(q):
    return q[0] >= -M and q[1] >= -M and q[0] + q[1] <= M


def f(q):
    t = math.radians(100)
    dx, dy = q[0] - C[0], q[1] - C[1]
    return (C[0] + (math.cos(t) * dx - math.sin(t) * dy) / 2, C[1] + (math.sin(t) * dx + math.cos(t) * dy) / 2)


def nearest_on_segment(a, b, q):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / (dx * dx + dy * dy)
    t = min(max(t, 0.0), 1.0)
    return (a[0] + t * dx, a[1] + t * dy)


assert all(cross(KP[i], KP[(i + 1) % 5], KP[(i + 2) % 5]) > 0 for i in range(5))  # convex, counterclockwise
assert all(abs(x) <= A and abs(y) <= A and in_s((x, y)) for x, y in KP)
assert all(in_k(f(q)) for q in KP)  # f(K) is the hull of the f(vertices), so f(K) lies in K
assert in_s(Y) and not in_k(Y)
PY = min((nearest_on_segment(KP[i], KP[(i + 1) % 5], Y) for i in range(5)), key=lambda q: math.dist(q, Y))
FPY = f(PY)
SAMPLE = [(-1 + i / 100, -1 + j / 100) for i in range(201) for j in range(201)]
assert all(math.dist(q, Y) >= math.dist(PY, Y) - 1e-9 for q in SAMPLE if in_k(q))
assert in_k(FPY) and math.dist(FPY, PY) > 0.3

ALT = ("A large triangle S contains the square from -1 to 1 in both coordinates, drawn dashed, and inside it a "
       "shaded convex pentagon K. A point y of S outside K is joined by a dashed line to its nearest point P_K y on "
       "the boundary of K, and an accent arrow goes from P_K y to the point f(P_K y) inside K.")


@figure("c21-nfix-projection", size=(2.9, 2.9), alt=ALT)
def projection(p):
    p.view(-2.25, 4.25, -2.25, 4.25)
    p.polygon([(-M, -M), (2 * M, -M), (-M, 2 * M)], color="ink", width=0.9)
    p.polygon([(-A, -A), (A, -A), (A, A), (-A, A)], color="muted", width=0.5, dash="dashed")
    p.region(KP, color="accent", edge="ink")
    p.helper(Y, PY)
    p.arrow(PY, FPY, color="accent", width=1.1)
    p.point(Y, r=1.7)
    p.label(Y, "y", pos="above left", gap=3)
    p.point(PY, r=1.7)
    p.label(PY, "P_K y", pos="left", gap=4)
    p.point(FPY, r=1.7, color="accent")
    p.label(FPY, "f(P_K y)", pos="right", gap=4, color="accent")
    p.label((0.35, 0.35), "K", gap=0)
    p.label((1.6, 1.6), "S", gap=0)
