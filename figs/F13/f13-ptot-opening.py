"""F13, Chapter 5, fig:ptot-opening. Four functions on a vertical axis whose marks are the towers of twos. The height of a
value y is slog(y): slog(y) = y - 1 for 0 <= y <= 1, and slog(y) = 1 + slog(log2(y)) for y > 1.
"""

import math

from mhb.figlib import FULL, figure


def slog(y):
    return y - 1 if y <= 1 else 1 + slog(math.log2(y))


def ackermann(m, n):
    """The closed forms for m <= 3."""
    return [n + 1, n + 2, 2 * n + 3, 2 ** (n + 3) - 3][m]


T = [1, 2, 4, 16, 65536]
assert [slog(t) for t in T] == [0, 1, 2, 3, 4] and all(b == 2 ** a for a, b in zip(T, T[1:]))
N = range(8)
DOUBLE = [slog(2 * x) for x in N]
POWER = [slog(2 ** x) for x in N]
TOWER = [float(x) for x in N]                             # slog(t(x)) = x
ACK = [slog(ackermann(x, x)) for x in range(4)] + [7.0]   # a(4) = t(7) - 3 is not visibly below t(7)
assert [ackermann(x, x) for x in range(4)] == [1, 3, 7, 61]
assert all(b >= a for f in (DOUBLE, POWER, TOWER, ACK) for a, b in zip(f, f[1:]))
assert DOUBLE[7] < POWER[7] < TOWER[7] and all(a < t for a, t in zip(ACK[:1], [0.5]))

HI = 3.1
ALT = ("Two axes. The horizontal one has the arguments 0 to 7. The vertical one has the marks 1, 2, 4, 16, 65536, and above "
       "them three marks for the next towers, all at the same distance, and 0 below them. The points of the tower function "
       "lie on a straight line from the mark 1 to the upper right corner. The points of the double and of the power of 2 "
       "lie on two flat curves, below the line from the argument 3 on, and the power is the higher one. The points of the "
       "Ackermann function lie above the line from the argument 1 on. They rise faster and go from the height of 61 at the "
       "argument 3 to the upper edge at the argument 4.")


@figure("f13-ptot-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx, y0, dy = 2.6, 1.2, 1.35, 0.83

    def at(x, h):
        return (x0 + dx * x, y0 + dy * h)

    c.arrow(at(-0.25, -1.25), at(7.6, -1.25), width=0.5)
    c.arrow(at(-0.25, -1.25), (at(-0.25, 0)[0], H - 0.02), width=0.5)
    for x in N:
        c.tick(at(x, -1.25), (0, 1))
        c.label((at(x, 0)[0], at(0, -1.25)[1] - 0.3), str(x), pos="center", size="footnotesize")
    for h, s in [(-1, "0"), *enumerate(["1", "2", "4", "16", r"65\,536", r"2^{65\,536}", "t(6)", "t(7)"])]:
        c.tick(at(-0.25, h), (1, 0))
        c.label((at(-0.25, 0)[0] - 0.15, at(0, h)[1]), s, pos="left", size="footnotesize", gap=0)
        if h >= 0:
            c.segment(at(-0.25, h), at(7.4, h), color="light", width=0.4)
    for k, (f, name, x, h) in enumerate(((DOUBLE, "$2x$", 7, DOUBLE[7]), (POWER, "$2^x$", 7, POWER[7]),
                                         (TOWER, "tower $t(x)$", 6, 6.0), (ACK, "Ackermann $a(x)$", 4, 6.5)), 1):
        pts = [at(x, h) for x, h in enumerate(f)]
        c.polyline(pts, color=f"series{k}", width=1.2)
        c.points(pts, color=f"series{k}", r=1.8)
        px, py = at(x, h)
        if k < 3:
            c.text((px + 0.2, py), name, pos="right", size="small", color=f"series{k}", gap=0)
        elif k == 3:
            c.text((px + 0.25, py - 0.2), name, pos="right", size="small", color="series3", gap=0)
        else:
            c.text((px - 0.3, py), name, pos="left", size="small", color="series4", gap=0)
