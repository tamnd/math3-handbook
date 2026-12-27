"""N23, Chapter 7, fig:hygf-poles. The path of Barnes between the two sets of poles.

a = 1/2 + 3i/10 and b = -7/10 - 3i/10. The program checks with winding numbers that the poles -a - n and -b - n are on the
left of the path and that the poles 0, 1, 2, ... are on its right.
"""

import cmath
import math

from mhb.figlib import FULL, figure

A, B = complex(0.5, 0.3), complex(-0.7, -0.3)
H = 1.6
KNOTS = [(-0.2, -H), (-0.2, -1.1), (-0.2, -0.6), (-0.19, -0.2), (-0.02, 0.17), (0.45, 0.1), (0.95, 0.22), (0.98, 0.5), (0.6, 0.72),
         (0.1, 0.78), (-0.15, 1.05), (-0.2, 1.35), (-0.2, H)]


def smooth(p, n=12):
    """A Catmull-Rom curve through the knots."""
    q = [p[0], *p, p[-1]]
    out = []
    for i in range(1, len(q) - 2):
        for j in range(n):
            t = j / n
            out.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
                             for a, b, c, d in zip(q[i - 1], q[i], q[i + 1], q[i + 2])))
    return out + [p[-1]]


PATH = smooth(KNOTS)
LEFT_A = [-A - n for n in range(4)]
LEFT_B = [-B - n for n in range(5)]
RIGHT = [complex(n, 0) for n in range(6)]


def inside(s):
    """True if s is on the left of the path: the path and a far detour through the left half-plane go around s once."""
    loop = [complex(*p) for p in PATH] + [complex(-99, H), complex(-99, -H)]
    ang = sum(cmath.phase((loop[(i + 1) % len(loop)] - s) / (loop[i] - s)) for i in range(len(loop)))
    return round(ang / (2 * math.pi)) == 1


assert all(inside(s) for s in LEFT_A + LEFT_B) and not any(inside(s) for s in RIGHT)
assert all(min(abs(complex(*p) - s) for p in PATH) > 0.12 for s in LEFT_A + LEFT_B + RIGHT)
assert LEFT_B[0] == complex(0.7, 0.3)

ALT = ("The plane of s. Two rows of filled dots go to the left, one a little below the real axis from -0.5 on, and one a "
       "little above it from 0.7 on. Open dots are at 0, 1, 2, 3, 4, 5. A path comes from below at -0.2, passes between "
       "the open dot 0 and the filled dots on the left, turns right above 0, goes around the filled dot at 0.7 and then up. "
       "A vertical dashed line is between 3 and 4.")


@figure("n23-hygf-poles", size=(FULL * 0.85, 1.9), alt=ALT)
def poles(c):
    c.view(-4.0, 5.7, -H, H)
    c.arrow((-3.9, 0), (5.6, 0), color="muted", width=0.5)
    c.path(PATH[:20], color="series1", width=1.4, arrow="->")
    c.path(PATH, color="series1", width=1.4)
    for s in LEFT_A:
        c.point((s.real, s.imag), color="series2")
    for s in LEFT_B:
        c.point((s.real, s.imag), color="series3")
    for s in RIGHT:
        c.point((s.real, s.imag), color="ink", hollow=True)
        c.label((s.real, s.imag), str(int(s.real)), pos="below right" if s.real < 0.5 else "below", size="scriptsize", gap=4)
    c.segment((3.5, -H), (3.5, H), color="series4", width=0.9, dash="dashed")
    c.label((3.5, 1.2), r"\operatorname{Re} s = N + \frac12", pos="right", size="scriptsize", color="series4", gap=3)
    c.label((-0.5, -0.3), "-a", pos="below left", size="scriptsize", color="series2", gap=3)
    c.label((0.7, 0.3), "-b", pos="above", size="scriptsize", color="series3", gap=3)
    c.label((-0.2, -1.2), "L", pos="left", size="small", color="series1", gap=4)
