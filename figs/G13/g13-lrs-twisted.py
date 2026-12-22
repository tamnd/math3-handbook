"""G13, Chapter 1, fig:lrs-twisted. The sheets -1, 0 and 1 of the constant and of the twisted sheaf over a circle.

The sheet n over the angle t is drawn at the distance n W from the middle curve, in a direction that turns by half the angle
q t. For q = 0 this is the constant sheaf. For q = 1 the direction is reversed after one turn, as the sign -1 on one overlap
does. The program checks where the sheets end after one and after two turns, and that the global sections are the fixed n.
"""

import math

from mhb.figlib import FULL, figure

W, TILT, BASE = 0.5, 0.16, -1.05


def point(n, t, q):
    a = math.pi / 2 if q == 0 else t / 2
    r, z = 1.3 + n * W * math.cos(a) * 0.75, n * W * math.sin(a)
    return r * math.cos(t), TILT * r * math.sin(t) + z


same = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1]) < 1e-9
for q in (0, 1):
    sign = -1 if q else 1
    for n in (-1, 0, 1):
        assert same(point(n, 2 * math.pi, q), point(sign * n, 0, q))        # after one turn
        assert same(point(n, 4 * math.pi, q), point(n, 0, q))               # after two turns
    assert [n for n in range(-5, 6) if sign * n == n] == ([0] if q else list(range(-5, 6)))



def pieces(zero, other, gap=0.03):
    """The parts of the curve zero that keep the distance gap from the drawn curve other. The start is far from it."""
    runs = [[]]
    for p in zero:
        if all(math.hypot(p[0] - x[0], p[1] - x[1]) > gap for x in other):
            runs[-1].append(p)
        elif runs[-1]:
            runs.append([])
    runs = [r for r in runs if len(r) > 1]
    assert len(runs) == (3 if other else 1)         # two crossings in the plane cut the closed curve, begun at t = 0
    return runs


ALT = ("Two panels, each with a circle X at the bottom. Left: three separate closed curves lie above the circle, one over the "
       "other, for the sheets -1, 0 and 1 of the constant sheaf. Right: the sheet 0 is a closed curve, and the sheets 1 and -1 "
       "form one curve that closes after two turns, like the edge of a Moebius band. The sheet 0 has a gap at the two places where "
       "the drawing of this curve passes over it.")


@figure("g13-lrs-twisted", size=(FULL, 2.5), panels=2, alt=ALT)
def twisted(*cs):
    for q, c in enumerate(cs):
        N = 240
        turn = [2 * math.pi * i / N for i in range(N + 1)]
        c.curve([(1.3 * math.cos(t), TILT * 1.3 * math.sin(t) + BASE) for t in turn], color="ink", width=1.0)
        zero = [point(0, t, q) for t in turn]
        double = [point(1, 2 * t, q) for t in turn] if q else []
        for run in pieces(zero, double):
            c.curve(run, color="muted", width=1.0, dash="dashed")
        if q:
            c.curve(double, color="accent", width=1.2)
        else:
            for n in (-1, 1):
                c.curve([point(n, t, q) for t in turn], color="accent", width=1.2)
        for n in (-1, 0, 1):
            p = point(n, math.pi, q)
            c.point(p, str(n), pos="left", color="ink", size="footnotesize")
        c.point((-1.3, BASE), "X", pos="left", color="ink", size="footnotesize")
        c.label((1.75, 0), r"\underline{\mathbb{Z}}" if q == 0 else r"\mathcal{T}", pos="right")
