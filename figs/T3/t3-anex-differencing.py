"""T3, Chapter 9, fig:anex-differencing. The pairs (n, n + h) in a square with N = 9; the diagonal h = 3 is black.

The program checks the number of pairs on each diagonal, N - |h|, and their sum N^2."""

from mhb.figlib import HALF, figure

N, H = 9, 3
D = {h: [(n, n + h) for n in range(1, N + 1) if 1 <= n + h <= N] for h in range(1 - N, N)}
assert all(len(D[h]) == N - abs(h) for h in D) and sum(map(len, D.values())) == N * N
ALT = ("A square of 9 by 9 points with the coordinates n and n + h. Thin parallel lines join the points of each diagonal. The "
       "six points of the diagonal h = 3, from (1, 4) to (6, 9), are black and larger. The others are grey.")


@figure("t3-anex-differencing", size=(HALF + 0.3, 2.7), alt=ALT)
def differencing(c):
    c.axes(0, 9.4, 0, 9.4, xlabel="n", ylabel="n + h", xticks=[1, 3, 6, 9], yticks=[1, 4, 9], over=0.7, zero="")
    for h, pts in D.items():
        if len(pts) > 1:
            c.segment(pts[0], pts[-1], color="accent" if h == H else "light", width=1.0 if h == H else 0.5)
        for p in pts:
            c.point(p, color="ink" if h == H else "muted", r=2.1 if h == H else 1.1)
    c.label((6, 9), "h = 3", pos="above", size="footnotesize", gap=4)
    c.label((9, 9), "h = 0", pos="right", size="footnotesize", gap=4)
