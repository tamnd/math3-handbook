"""D11, Chapter 5, fig:php-circle. Eight integers around a circle with sum 1, and the walk of their partial sums.

Left: the numbers 2, -3, 1, 3, -4, 2, -1, 1 around a circle, read clockwise from the top. Right: the partial sums
P_0 = 0, P_1, ..., P_8 = 1 from the top number. The method: the program computes the partial sums, finds that the
least value -1 is taken at k = 2 and k = 5, and checks that the start after the last least partial sum, the number
at place 5, is the only start from which all eight partial sums are positive.
"""

import math

from mhb.figlib import FULL, figure, tint

A = [2, -3, 1, 3, -4, 2, -1, 1]
N = len(A)
assert sum(A) == 1
P = [sum(A[:k]) for k in range(N + 1)]
assert P == [0, 2, -1, 0, 3, -1, 1, 0, 1]
LOW = min(P[:N])
LAST = max(k for k in range(N) if P[k] == LOW)
assert LOW == -1 and LAST == 5


def good(s):
    t = 0
    for m in range(N):
        t += A[(s + m) % N]
        if t <= 0:
            return False
    return True


assert [s for s in range(N) if good(s)] == [LAST]

ALT = ("Left: eight numbers in circles around a ring, read clockwise from the top: 2, -3, 1, 3, -4, 2, -1, 1. The "
       "number 2 at the lower left is marked as the start. Right: a zigzag walk of the partial sums over the "
       "places 0 to 8, starting at 0 and ending at 1. Its lowest value -1 is reached twice, at places 2 and 5, on "
       "a dashed line, and the later of the two is marked. From there the walk stays above the dashed line.")


@figure("d11-php-circle", size=(FULL, 2.3), panels=2, alt=ALT)
def circle(c, d):
    cx, cy, r = 1.1, 1.1, 0.9
    c.circle((cx, cy), r, color=tint("ink", 0.6), width=0.5)
    for k, a in enumerate(A):
        t = math.radians(90 - 360 * k / N)
        p = (cx + r * math.cos(t), cy + r * math.sin(t))
        hot = k == LAST
        c.circle(p, 0.16, color="accent" if hot else "ink", width=0.9 if hot else 0.5, fill="white")
        c.label(p, str(a), pos="center", size="footnotesize", color="accent" if hot else "ink")
    arc = [(cx + 0.5 * math.cos(math.radians(a)), cy + 0.5 * math.sin(math.radians(a))) for a in range(120, 39, -5)]
    c.path(arc, color="ink", width=0.6, arrow="->")
    x0, sx, sy, y0 = 0.3, 0.27, 0.32, 1.1
    d.segment((x0, y0), (x0 + N * sx + 0.1, y0), color="ink", width=0.5)
    d.segment((x0, y0 + LOW * sy), (x0 + N * sx, y0 + LOW * sy), color="muted", width=0.5, dash="dashed")
    pts = [(x0 + k * sx, y0 + v * sy) for k, v in enumerate(P)]
    d.polyline(pts[:LAST + 1], color="ink", width=0.9)
    d.polyline(pts[LAST:], color="accent", width=1.3)
    for k, p in enumerate(pts):
        d.point(p, r=1.6, color="accent" if k >= LAST else "ink")
        d.label((x0 + k * sx, y0 - 1.25 * sy), str(k), pos="below", size="scriptsize")
    d.label((x0, y0), "0", pos="left", size="scriptsize")
    d.label((x0, y0 + LOW * sy), "-1", pos="left", size="scriptsize")
    d.label((x0, y0 + 3 * sy), "3", pos="left", size="scriptsize")
    d.segment((x0 - 0.04, y0 + 3 * sy), (x0, y0 + 3 * sy), color="ink", width=0.5)
