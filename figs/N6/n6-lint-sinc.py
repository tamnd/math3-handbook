"""N6, Chapter 5, fig:lint-sinc. The humps of sin x / x and of |sin x| / x.

On (0, 4 pi], sin x / x in ink with its humps shaded, positive humps in one series colour and negative in another,
and |sin x| / x dashed. The program checks that the area of the n-th hump of |sin x| / x is at least 2/(n pi) for
n = 1, ..., 4.
"""

import math

from mhb.figlib import FULL, figure


def s(x):
    return math.sin(x) / x if x != 0 else 1.0


def hump(n, m=4000):
    a = (n - 1) * math.pi
    return sum(abs(s(a + math.pi * (i + 0.5) / m)) for i in range(m)) * math.pi / m


for n in range(1, 5):
    assert hump(n) >= 2 / (n * math.pi), n

ALT = ("The graph of sin x over x from 0 to 4 pi. It starts at height 1 and swings above and below the axis with "
       "shrinking humps. The humps above the axis are shaded in one colour and those below in another. A dashed "
       "curve shows the absolute value, whose humps all lie above the axis.")


@figure("n6-lint-sinc", size=(FULL * 0.9, 2.2), aspect="auto", alt=ALT)
def sinc(p):
    T = 4 * math.pi
    p.axes(0, T + 0.3, -0.3, 1.1, xlabel="x", ylabel="", xticks=[math.pi * k for k in range(1, 5)],
           xticklabels=[r"\pi", r"2\pi", r"3\pi", r"4\pi"], yticks=[1], over=0.2)
    for n in range(1, 5):
        a, b = (n - 1) * math.pi, n * math.pi
        col = "series1" if n % 2 == 1 else "series2"
        pts = [(a, 0.0)] + [(a + (b - a) * i / 80, s(a + (b - a) * i / 80)) for i in range(81)] + [(b, 0.0)]
        p.region(pts, color=col, k=0.6)
    p.function(lambda x: abs(s(x)), 0.001, T, n=400, color="muted", width=0.8, dash="dashed")
    p.function(s, 0.001, T, n=400, color="ink", width=1.1)
