"""D11, Chapter 10, fig:cgeo-colombian. The two halves of the solution of IMO 2013, Problem 2, for n = 3.

Red points are filled dots and blue points are hollow dots. Left: three red and four blue points on a circle, with
the colours alternating except at one pair of blue neighbours. There are six changes of colour round the circle, and
a line meets the circle at most twice, so fewer than three lines cannot separate the colours. Three lines, each
cutting off one red point, do separate them. Right: two points A and B of the same colour, and two lines parallel to
AB, one on each side and close to it. The strip between them holds A and B and no other point. The method: the
program checks the six changes of colour, checks on both sides that points with the same position relative to all
lines have the same colour, and checks that the strip on the right holds exactly A and B.
"""

import math

from mhb.figlib import FULL, figure

ANG = [90 + 360 * i / 7 for i in range(7)]
CIRC = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in ANG]
COL = ["r", "b", "r", "b", "r", "b", "b"]
assert COL.count("r") == 3 and sum(COL[i] != COL[(i + 1) % 7] for i in range(7)) == 6


def chord_off(i, depth=0.8):
    # the line perpendicular to the radius at point i, at distance depth from the centre
    a = math.radians(ANG[i])
    return (math.cos(a), math.sin(a), depth)


LINES_L = [chord_off(i) for i in range(7) if COL[i] == "r"]


def pattern(p, lines):
    return tuple(a * p[0] + b * p[1] > c for a, b, c in lines)


def good(pts, cols, lines):
    seen = {}
    for p, k in zip(pts, cols):
        if seen.setdefault(pattern(p, lines), k) != k:
            return False
    return True


assert good(CIRC, COL, LINES_L)

PTS_R = [(0.2, 0.3), (1.9, 1.2), (0.7, 1.9), (2.6, 0.2), (1.4, -0.4), (-0.4, 1.4), (2.2, 2.1), (-0.2, -0.5)]
COL_R = ["r", "r", "b", "b", "r", "b", "r", "b"]
A, B = PTS_R[0], PTS_R[1]
DX, DY = B[0] - A[0], B[1] - A[1]
NRM = (-DY / math.hypot(DX, DY), DX / math.hypot(DX, DY))
EPS = 0.22
H0 = NRM[0] * A[0] + NRM[1] * A[1]
STRIP = [p for p in PTS_R if abs(NRM[0] * p[0] + NRM[1] * p[1] - H0) < EPS]
assert STRIP == [A, B]
LINES_R = [(NRM[0], NRM[1], H0 + EPS), (NRM[0], NRM[1], H0 - EPS)]

ALT = ("Left: seven dots on a dashed circle, three filled and four hollow, alternating except for two neighbouring "
       "hollow dots. Three lines each cut off one filled dot near the circle. Right: eight scattered dots, filled and "
       "hollow. Two parallel lines run close to the segment between two filled dots A and B, one on each side, and "
       "no other dot lies between them.")


def draw_line(c, a, b, k, t=4.0):
    f = (a * k, b * k)
    u = (-b, a)
    c.segment((f[0] - t * u[0], f[1] - t * u[1]), (f[0] + t * u[0], f[1] + t * u[1]), color="accent", width=1.0)


def dot(c, p, k):
    c.point(p, r=2.3, hollow=k == "b")


@figure("d11-cgeo-colombian", size=(FULL, 2.4), panels=2, alt=ALT)
def colombian(left, right):
    left.view(-1.5, 1.5, -1.4, 1.4)
    left.circle((0.0, 0.0), 1.0, color="muted", width=0.6, dash="dashed")
    for a, b, k in LINES_L:
        draw_line(left, a, b, k)
    for p, k in zip(CIRC, COL):
        dot(left, p, k)
    right.view(-0.9, 3.1, -1.0, 2.5)
    for a, b, k in LINES_R:
        draw_line(right, a, b, k, t=6.0)
    right.segment(A, B, color="muted", width=0.6, dash="dashed")
    for p, k in zip(PTS_R, COL_R):
        dot(right, p, k)
    right.label(A, "A", pos="below left")
    right.label(B, "B", pos="above", halo=True)
