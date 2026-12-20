"""F5, Chapter 13, fig:mrdp-growth. The growth of the Pell sequences y_n(a) for a = 2, 4, 10 and 1 <= n <= 12.

The points are log_10 y_n(a) from pell, the mirror of PellBig. Around each sequence a band runs between the lines
log_10 (2a - 1)^(n - 1) and log_10 (2a)^(n - 1). The program checks in integers that every point lies in its band,
(2a - 1)^(n - 1) <= y_n(a) <= (2a)^(n - 1).
"""
import math

from f5mrdp import pell

from mhb.figlib import FULL, figure, tint

AS, N = (2, 4, 10), 12
Y = {a: pell(a, N)[1] for a in AS}
assert all((2 * a - 1) ** (n - 1) <= Y[a][n] <= (2 * a) ** (n - 1) for a in AS for n in range(1, N + 1))
assert Y[2][:5] == [0, 1, 4, 15, 56]
TOPE = 15
assert 10 ** (TOPE - 1) < Y[10][N] < 10 ** TOPE

ALT = ("A plot with n from 1 to 12 across and y_n(a) on a logarithmic scale from 1 to 10 to the 15. Three rows of "
       "points, for a = 2, 4 and 10, each nearly on a straight line, steeper for larger a. Around each row a thin "
       "band between the lines (2a - 1) to the n - 1 and (2a) to the n - 1.")

SX, SY = 0.6, 0.28


def pt(n, v):
    return (SX * n, SY * v)


@figure("f5-mrdp-growth", size=(FULL, 2.2), alt=ALT)
def growth(c):
    c.path([pt(0, 0), pt(N + 0.8, 0)], color="ink", width=0.4, arrow="->")
    c.path([pt(0, 0), pt(0, TOPE + 0.8)], color="ink", width=0.4, arrow="->")
    for n in (1, 4, 8, 12):
        c.tick(pt(n, 0), (0, 1))
        c.label(pt(n, 0), str(n), pos="below", size="scriptsize")
    c.label(pt(N + 0.8, 0), "n", pos="right", size="footnotesize")
    for e in (0, 5, 10, 15):
        c.tick(pt(0, e), (1, 0))
        c.label(pt(0, e), f"10^{{{e}}}", pos="left", size="scriptsize")
    for a in AS:
        lo = [pt(n, (n - 1) * math.log10(2 * a - 1)) for n in range(1, N + 1)]
        hi = [pt(n, (n - 1) * math.log10(2 * a)) for n in range(1, N + 1)]
        c.path(lo + hi[::-1], closed=True, color=None, fill=tint("accent", 0.85))
        c.polyline(lo, color="muted", width=0.3)
        c.polyline(hi, color="muted", width=0.3)
        for n in range(1, N + 1):
            c.point(pt(n, math.log10(Y[a][n])), r=1.4, color="accent")
        c.label(pt(N, math.log10(Y[a][N])), f"a = {a}", pos="right", size="scriptsize")
