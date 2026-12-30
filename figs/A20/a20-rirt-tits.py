"""A20, Chapter 4, fig:rirt-tits. Images of the fundamental chamber C = {x_1, x_2 >= 0} in the coordinates
x_i = <alpha_i, h>, where r_i acts by x_j -> x_j - a_ij x_i. The program applies all words of length at most N in the
two reflections to the two edge rays of C. Checked: (a) for A_2 there are exactly six chambers, and their edges are the
three lines x_1 = 0, x_2 = 0, x_1 + x_2 = 0; (b) for A_1^(1) modulo RK the point (1 - t, t) of the line x_0 + x_1 = 1
goes to (1 + t, -t) under r_1 and to (t - 1, 2 - t) under r_0, so the chambers are the cones over [k, k + 1], and
the words of length at most 6 give the cones for -6 <= k <= 6; (c) for
(2, -3; -3, 2) the slopes of the edge rays tend to (-3 + sqrt 5)/2 and (-3 - sqrt 5)/2. Panel (c) draws the edges of C,
r_1 C and r_2 C and the two limit rays (dashed); every other edge of a word of length at most 7 lies within half a
degree of a limit ray, so it would not show apart from it."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402
from math import atan2, cos, sin, sqrt  # noqa: E402


def act(A, i, x):
    """r_i on the coordinates x_j = <alpha_j, h>: <alpha_j, r_i h> = <r_i alpha_j, h> = x_j - a_ij x_i."""
    return tuple(x[j] - A[i][j] * x[i] for j in range(2))


def chambers(A, n):
    """The images w(C), as pairs of edge vectors, for all words w of length at most n."""
    out, layer = set(), {((1, 0), (0, 1))}
    for _ in range(n + 1):
        out |= layer
        layer = {tuple(sorted((act(A, i, u), act(A, i, v)))) for u, v in layer for i in range(2)} - out
    return out


def direction(v):
    a = atan2(v[1], v[0])
    return (cos(a), sin(a))


A2 = ((2, -1), (-1, 2))
AFF = ((2, -2), (-2, 2))
HYP = ((2, -3), (-3, 2))

CH_A = chambers(A2, 6)
assert len({frozenset((direction(u), direction(v))) for u, v in CH_A}) == 6
RAYS_A = {direction(v) for ch in CH_A for v in ch}
assert all(abs(d[0]) < 1e-12 or abs(d[1]) < 1e-12 or abs(d[0] + d[1]) < 1e-12 for d in RAYS_A)
assert len(RAYS_A) == 6

for k in range(-5, 6):
    t = Fraction(k, 3)
    assert act(AFF, 1, (1 - t, t)) == (1 + t, -t) and act(AFF, 0, (1 - t, t)) == (t - 1, 2 - t)
CH_B = chambers(AFF, 6)
EDGES_B = sorted({v[1] for ch in CH_B for v in ch if v[0] + v[1] == 1})
assert EDGES_B == list(range(-6, 8))            # the points t = -6, ..., 7 of the line: cones over [k, k + 1]
RAYS_B = [(1 - t, t) for t in range(-6, 8)]

CH_C = chambers(HYP, 7)
RAYS_C = sorted({v for ch in CH_C for v in ch}, key=lambda v: atan2(v[1], v[0]))
M1, M2 = (-3 + sqrt(5)) / 2, (-3 - sqrt(5)) / 2
for v in RAYS_C:
    assert v[0] + v[1] != 0
    if v[0] != 0 and abs(v[0]) + abs(v[1]) > 50:
        s = v[1] / v[0]
        assert min(abs(s - M1), abs(s - M2)) < 0.01
assert ((1, 0) in RAYS_C) and ((0, 1) in RAYS_C) and ((3, -1) in RAYS_C) and ((-1, 3) in RAYS_C)
LIM = [(1, M1), (-1, -M2)]                          # the limits of the edges (3, -1), (8, -3), ... and (-1, 3), ...
SHOWN_C = [(1, 0), (0, 1), (3, -1), (-1, 3)]        # the edges of C, r_2 C and r_1 C
for v in RAYS_C:                                    # every other edge is within half a degree of a limit ray
    if v not in SHOWN_C:
        assert min(abs(atan2(v[1], v[0]) - atan2(m[1], m[0])) for m in LIM) < 0.5 * 3.14159 / 180

ALT = ("Three panels, each with axes x_1 and x_2 (x_0 and x_1 in the middle panel) and the first quadrant shaded as "
       "the chamber C. Left, A_2: three lines through the origin, the two axes and the line x_1 + x_2 = 0, cut the "
       "plane into six cones. Middle, A_1^(1): a dashed line x_0 + x_1 = 1 with marks at integer steps, and rays from "
       "the origin through the marks; the rays crowd toward the line x_0 + x_1 = 0, which is dotted. Right, "
       "(2, -3; -3, 2): besides C, two thin cones r_1 C and r_2 C next to the axes, and just beyond them two dashed "
       "rays in the second and fourth quadrants, toward which all further chambers crowd.")

R = 2.4


def ray(c, v, **kw):
    d = direction(v)
    c.segment((0, 0), (4 * d[0], 4 * d[1]), **kw)


def frame(c, a, b):
    c.view(-R, R, -R, R)
    c.region([(0, 0), (R, 0), (R, R), (0, R)])
    c.label((R - 0.05, 0), a, pos="below left", size="scriptsize", gap=2.0)
    c.label((0, R - 0.05), b, pos="below left", size="scriptsize", gap=2.0)
    c.label((1.2, 1.2), "C", pos="center", size="footnotesize")


@figure("a20-rirt-tits", size=(FULL, 2.0), panels=3, aspect="equal", alt=ALT)
def draw(a, b, c):
    frame(a, "x_1", "x_2")
    for v in RAYS_A:
        ray(a, v, color="ink", width=0.6)
    a.caption = r"$A_2$"

    frame(b, "x_0", "x_1")
    for v in RAYS_B:
        ray(b, v, color="ink", width=0.6)
    b.segment((-R, R + 1), (R + 1, -R), color="muted", width=0.6, dash="dashed")
    b.segment((-R, R), (R, -R), color="muted", width=0.6, dash="dotted")
    b.caption = r"$A_1^{(1)}$"

    frame(c, "x_1", "x_2")
    for v in SHOWN_C:
        ray(c, v, color="ink", width=0.6)
    for v in LIM:
        d = direction(v)
        c.segment((0, 0), (4 * d[0], 4 * d[1]), color="accent", width=0.6, dash="dashed")
    c.caption = r"$(2, -3; -3, 2)$"
