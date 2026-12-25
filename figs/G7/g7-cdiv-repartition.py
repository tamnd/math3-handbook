"""G7, Chapter 8, fig:cdiv-repartition. Polar parts at 0, 1, 3 and 4 and one function that has all of them.

The function is 1/t - 1/(t - 1) + 1/(t - 3)^2 - 1/(t - 4). The program checks at each of the four points that the difference
between the function and its polar part stays bounded.
"""

from mhb.figlib import WIDE, figure, style

PARTS = {0: lambda t: 1 / t, 1: lambda t: -1 / (t - 1), 3: lambda t: 1 / (t - 3)**2, 4: lambda t: -1 / (t - 4)}


def f(t):
    return sum(g(t) for g in PARTS.values())


for a, g in PARTS.items():
    for h in (1e-3, -1e-3, 1e-5, -1e-5):
        assert abs(f(a + h) - g(a + h)) < 2.1 < abs(g(a + h))

X0, X1, Y = -1.4, 5.4, 12.0
SIDE = {0: "below right", 1: "below left", 3: "below right", 4: "below left"}
ALT = ("Two charts with the same horizontal axis. The upper one shows near each of 0, 1, 3 and 4 only the polar part. The "
       "lower one shows one function on the whole line that goes to infinity in the same way at the four points.")


def frame(c):
    c.view(X0 - 0.2, X1 + 0.5, -Y - 1, Y + 1)
    c.path([(X0, 0), (X1 + 0.2, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((X1 + 0.2, 0), "t", pos="below", gap=4)
    for a in PARTS:
        c.segment((a, -Y), (a, Y), color="muted", width=style.CONSTR, dash="dashed")
        c.label((a, 0), str(a), pos=SIDE[a], size="footnotesize", gap=2.5)


@figure("g7-cdiv-repartition", size=(WIDE * 0.95, 2.9), panels=2, cols=1, alt=ALT, aspect="auto")
def repartition(a, b):
    frame(a)
    for p, g in PARTS.items():
        a.function(g, p - 0.47, p - 1e-4, n=300, ymax=Y, color="ink", width=style.CURVE)
        a.function(g, p + 1e-4, p + 0.47, n=300, ymax=Y, color="ink", width=style.CURVE)
    frame(b)
    ends = [X0, 0, 1, 3, 4, X1]
    for u, v in zip(ends, ends[1:]):
        b.function(f, u + 1e-4, v - 1e-4, n=500, ymax=Y)
