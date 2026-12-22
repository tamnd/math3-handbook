"""N8, Chapter 10, fig:pont-torus. The torus with the character e^(i(2 a + b)), and its dual Z^2.

The character is 1 on the lines 2a + b = 2 pi m. In the square [0, 2 pi]^2 these are the segments for m = 1 and m = 2
(m = 0 and m = 3 meet only corners). They have the direction (1, -2), which is perpendicular to (2, 1).
"""

import cmath
import math

from mhb.figlib import FULL, figure

T = 2 * math.pi
N = (2, 1)


def level(m):
    """The segment of N[0] a + N[1] b = m T in the square, from the points where it meets the four sides."""
    pts = set()
    for s in (0.0, T):
        b = (m * T - N[0] * s) / N[1]
        a = (m * T - N[1] * s) / N[0]
        if -1e-9 <= b <= T + 1e-9:
            pts.add((round(s, 9), round(b, 9)))
        if -1e-9 <= a <= T + 1e-9:
            pts.add((round(a, 9), round(s, 9)))
    return sorted(pts)


LINES = [level(m) for m in (1, 2)]
for p, q in LINES:
    for s in (0, 0.3, 1):
        a, b = p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])
        assert abs(cmath.exp(1j * (N[0] * a + N[1] * b)) - 1) < 1e-6
    assert abs(N[0] * (q[0] - p[0]) + N[1] * (q[1] - p[1])) < 1e-6
assert len(level(0)) == len(level(3)) == 1

ALT = ("Left: a square with sides from 0 to 2 pi and two parallel lines of slope -2 across it, and a short arrow "
       "perpendicular to one of them. Right: the points of the plane with whole coordinates from -3 to 3, with an "
       "arrow from the origin to the point (2, 1).")


@figure("n8-pont-torus", size=(FULL * 0.95, 2.4), panels=2, share=False, aspect="equal", alt=ALT)
def torus(left, right):
    left.axes(0, T, 0, T, xlabel=r"\theta_1", ylabel=r"\theta_2", xticks=[T], yticks=[T], xticklabels=[r"2\pi"],
              yticklabels=[r"2\pi"], over=0.7)
    left.polyline([(T, 0), (T, T), (0, T)], color="muted", width=0.7)
    for p, q in LINES:
        left.segment(p, q, color="accent", width=1.3)
    (p, q) = LINES[1]
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    left.arrow(m, (m[0] + 0.5 * N[0], m[1] + 0.5 * N[1]), width=1.0)
    right.axes(-3, 3, -3, 3, xlabel="n_1", ylabel="n_2", xticks=(), yticks=(), over=0.6)
    for i in range(-3, 4):
        for j in range(-3, 4):
            if (i, j) != N:
                right.point((i, j), r=1.4)
    right.arrow((0, 0), N, width=1.0)
    right.point(N, color="accent", r=2.4)
    right.label(N, "(2,1)", pos="above", size="footnotesize", color="accent", halo=True)
