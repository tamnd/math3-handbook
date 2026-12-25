"""G13, Chapter 9, fig:lbd-blow-up. The cuspidal curve in the plane and its lift to a piece of the blow-up."""

from mhb.figlib import FULL, figure

T, N = 1.18, 60
f = lambda t: (t ** 2, t ** 3)
g = lambda t: (t ** 2, t)
b = lambda p: (p[0], p[0] * p[1])
CS = [-1.0, -0.6, 0.6, 1.0]
ts = [T * (2 * i / N - 1) for i in range(N + 1)]
assert all(abs(b(g(t))[1] - f(t)[1]) < 1e-12 for t in ts)
assert all(g(c)[1] == c and abs(f(c)[1] - c * f(c)[0]) < 1e-12 for c in CS)     # the point t = c lies on s = c and on y = cx

ALT = ("Left, a vertical line with the points t = -1, -0.6, 0, 0.6 and 1. Middle, the parabola x = s squared, which touches the thick "
       "vertical line E at the point s = 0, and four horizontal lines. Right, a curve with a cusp at the origin and four lines through "
       "the origin. Arrows g and b lead from left to right.")


@figure("g13-lbd-blow-up", size=(FULL, 2.5), alt=ALT)
def blow_up(c):
    U = 1.35
    M, P = 3.3, 7.9
    X0, X1 = -0.75, 1.55
    left = lambda t: (0, U * t)
    mid = lambda p: (M + U * p[0], U * p[1])
    right = lambda p: (P + U * p[0], U * p[1])
    c.segment(left(-1.35), left(1.35), color="accent", width=1.3)
    for k in CS:
        c.segment(mid((X0, k)), mid((X1, k)), color="muted", width=0.6)
        m = min(X1, 1.35 / abs(k))
        n = max(X0, -1.35 / abs(k))
        c.segment(right((n, n * k)), right((m, m * k)), color="muted", width=0.6)
    c.segment(mid((0, -1.35)), mid((0, 1.35)), color="ink", width=2.2)
    c.curve([mid(g(t)) for t in ts], color="accent", width=1.4)
    c.curve([right(f(t)) for t in ts], color="accent", width=1.4)
    for k in CS + [0]:
        kw = dict(color="ink" if k == 0 else "accent", r=2.8 if k == 0 else 2.0)
        c.point(left(k), **kw)
        c.point(mid(g(k)), **kw)
        c.point(right(f(k)), **kw)
    c.label(left(0), "t = 0", pos="left", gap=5, size="small")
    c.label(mid((0, 1.35)), "E", pos="above", gap=5)
    c.label(mid((X1, 1.0)), "s = c", pos="right", gap=4, size="small", color="muted")
    c.label(right((1.35, 1.35)), "y = cx", pos="right", gap=4, size="small", color="muted")
    c.arrow((0.45, 0), (M + U * X0 - 0.3, 0))
    c.label(((0.45 + M + U * X0 - 0.3) / 2, 0), "g", pos="above", gap=5)
    c.arrow((M + U * X1 + 0.35, 0), (P + U * X0 - 0.35, 0))
    c.label(((M + U * X1 + P + U * X0) / 2, 0), "b", pos="above", gap=5)
    c.label((0, -1.35 * U), r"\mathbb{A}^1", pos="below", gap=6)
    c.label(mid((0.4, -1.35)), r"(x, s)", pos="below", gap=6, size="small")
    c.label(right((0.4, -1.35)), r"(x, y)", pos="below", gap=6, size="small")
