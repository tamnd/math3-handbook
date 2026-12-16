"""G1, Chapter 8, fig:fil-compact. An ultrafilter on the square converges, by repeated quartering.

The unit square is cut into four half-open squares of side 1/2; the ultrafilter U takes one of them, and that one is
cut in four again. The drawn choices are the squares that contain the point x = (0.6, 0.35), of sides 1/2, 1/4, 1/8
and 1/16, in darker tints; the dashed lines show the cuts of each chosen square. The program computes each chosen
square as [i/2^k, (i+1)/2^k) x [j/2^k, (j+1)/2^k), checks that it contains x, that it lies in the one before, and
that its diameter sqrt(2) 2^-k is less than r once 2^-k < r / sqrt(2), so a ball B(x, r) contains it.
"""

import math

from mhb.figlib import FULL, figure

X = (0.6, 0.35)
K = 4


def chosen(k):
    s = 2.0 ** -k
    i, j = math.floor(X[0] / s), math.floor(X[1] / s)
    return (i * s, j * s, (i + 1) * s, (j + 1) * s)


SQS = [chosen(k) for k in range(K + 1)]
for k in range(1, K + 1):
    x0, y0, x1, y1 = SQS[k]
    p0, q0, p1, q1 = SQS[k - 1]
    assert x0 <= X[0] < x1 and y0 <= X[1] < y1
    assert p0 <= x0 and x1 <= p1 and q0 <= y0 and y1 <= q1
    assert math.isclose(x1 - x0, 2.0 ** -k)
for r in (0.5, 0.2, 0.1):
    k = next(k for k in range(1, 40) if math.sqrt(2) * 2.0 ** -k < r)
    x0, y0, x1, y1 = chosen(k)
    assert all(math.hypot(px - X[0], py - X[1]) < r for px in (x0, x1) for py in (y0, y1))
ALT = ("A unit square with four nested smaller squares, each a quarter of the one before, tinted darker as they "
       "shrink: sides one half, one quarter, one eighth and one sixteenth. Dashed lines cut each chosen square into "
       "four. All the squares hold a point x a little right of the middle and below it.")


def box(s):
    x0, y0, x1, y1 = s
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


@figure("g1-fil-compact", size=(FULL * 0.6, 2.7), alt=ALT)
def compact(c):
    c.view(-0.05, 1.05, -0.05, 1.05)
    for k, kk in zip(range(1, K + 1), (0.85, 0.72, 0.58, 0.42)):
        c.region(box(SQS[k]), color="accent", k=kk, edge="accent")
    for k in range(K):
        x0, y0, x1, y1 = SQS[k]
        xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
        c.segment((xm, y0), (xm, y1), color="muted", width=0.4, dash="dashed")
        c.segment((x0, ym), (x1, ym), color="muted", width=0.4, dash="dashed")
    c.polygon(box(SQS[0]), color="ink", width=0.7)
    c.point(X, r=1.2)
    c.label(X, "x", pos="above right", size="scriptsize", gap=2)
    c.label((0, 0), "0", pos="below left", size="scriptsize", gap=2)
    c.label((1, 1), "1", pos="above right", size="scriptsize", gap=2)
