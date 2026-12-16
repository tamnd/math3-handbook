"""G1, Chapter 12, fig:fsp-opening. A subbasic open set V(K, U) of the compact-open topology on C(R, R).

The window is the rectangle K x U with K = [2, 4] and U = (1.5, 3). The graph of f stays in the window over K and
leaves the strip of U outside K, so f lies in V(K, U). The graph of g rises above the window over K, so g does not.
The program checks both claims on a fine grid of K.
"""

import math

from mhb.figlib import FULL, figure

K = (2.0, 4.0)
U = (1.5, 3.0)


def f(x):
    return 2.2 + 0.45 * math.sin(1.3 * (x - 3)) + 0.35 * max(0.0, abs(x - 3) - 1) ** 2


def g(x):
    return 2.2 + 1.2 * math.sin(1.6 * (x - 2.2))


GRID = [K[0] + (K[1] - K[0]) * k / 200 for k in range(201)]
assert all(U[0] + 0.1 < f(x) < U[1] - 0.1 for x in GRID)
assert max(f(0.0), f(6.0)) > U[1]
assert any(not (U[0] < g(x) < U[1]) for x in GRID)
ALT = ("Axes with a shaded rectangle, the window K times U, where K is the interval from a to b on the x-axis and "
       "U an open interval on the y-axis. The graph of f crosses the window from side to side and stays inside it, "
       "and rises out of the strip of U outside K. The graph of g bulges above the top of the window over K.")


@figure("g1-fsp-opening", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-0.3, 6.3, -0.2, 4.2, xticks=(), yticks=())
    win = [(K[0], U[0]), (K[1], U[0]), (K[1], U[1]), (K[0], U[1])]
    c.region(win, color="accent", k=0.85, edge="accent", width=0.6)
    for y in U:
        c.segment((0, y), (K[0], y), color="muted", width=0.4, dash="dashed")
    c.segment((0, U[0]), (0, U[1]), color="accent", width=2.0)
    c.label((0, sum(U) / 2), "U", pos="left", size="scriptsize", color="accent")
    c.segment((K[0], 0), (K[1], 0), color="accent", width=2.0)
    c.label((K[0], 0), "a", pos="below", size="scriptsize")
    c.label((K[1], 0), "b", pos="below", size="scriptsize")
    c.label((sum(K) / 2, 0), "K", pos="below", size="scriptsize", color="accent")
    c.function(f, 0.05, 6.1, color="ink", width=1.1)
    c.function(g, 0.6, 5.0, color="muted", width=1.1, dash="dashed")
    c.label((6.1, f(6.1)), "f", pos="right", size="scriptsize")
    c.label((5.0, g(5.0)), "g", pos="right", size="scriptsize", color="muted")
    c.view(-0.6, 6.6, -0.5, 4.4)
