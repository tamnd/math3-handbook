"""N8, Chapter 2, fig:fejr-localization. Two functions equal near pi/2, and their partial sums there.

w is the square wave and g is 1 on (pi/4, 3pi/4) and 0 elsewhere on (-pi, pi]. Both are 1 near pi/2. For the
indicator of (a, b), S_N = (b - a)/(2 pi) + sum_{n <= N} (sin n(x - a) - sin n(x - b))/(pi n). The program checks this
form against the coefficients by a midpoint rule, and that S_N w - S_N g at pi/2 is smaller for N = 80 than for
N = 20 and below 0.02 there, while at 0.4 and at -pi/2 it stays near w - g = 1 and -1.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
A, B = PI / 4, 3 * PI / 4


def Sw(n, x):
    return 4 / PI * sum(math.sin(k * x) / k for k in range(1, n + 1, 2))


def Sg(n, x):
    return (B - A) / (2 * PI) + sum((math.sin(k * (x - A)) - math.sin(k * (x - B))) / (PI * k) for k in range(1, n + 1))


M = 40000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]
for k in (1, 2, 5):
    ck = sum(math.cos(k * x) for x in MID if A < x < B) / M     # the real part of 2 pi g^(k) / (2 pi)
    sk = sum(math.sin(k * x) for x in MID if A < x < B) / M
    want = Sg(k, 0.7) - Sg(k - 1, 0.7)
    assert abs(want - 2 * (ck * math.cos(k * 0.7) + sk * math.sin(k * 0.7))) < 1e-3


def diff(n, x):
    return Sw(n, x) - Sg(n, x)


assert abs(diff(80, PI / 2)) < abs(diff(20, PI / 2)) and abs(diff(80, PI / 2)) < 0.02
assert abs(diff(80, -PI / 2) + 1) < 0.02 and abs(diff(80, 0.4) - 1) < 0.05

ALT = ("Two panels. Left: the square wave w and the function g, which is 1 between pi/4 and 3pi/4, with their partial "
       "sums S_20; near pi/2 the two partial sums almost coincide. Right: the difference S_N w - S_N g for N = 20 and "
       "80; between pi/4 and 3pi/4 it is close to 0, away from the jumps it follows the step w - g, and the larger N stays "
       "closer.")


@figure("n8-fejr-localization", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def localization(left, right):
    for c in (left, right):
        c.axes(-PI - 0.1, PI + 0.3, -1.4, 1.5, xlabel=r"\theta", ylabel="", xticks=[-PI, PI / 2, PI],
               xticklabels=[r"-\pi", r"\frac{\pi}{2}", r"\pi"], yticks=[1], over=0.2, zero="")
        c.region([(A, -1.4), (B, -1.4), (B, 1.5), (A, 1.5)], color="muted", k=0.88)
    left.function(lambda x: Sw(20, x), -PI, PI, n=700, color="series1", width=0.8)
    left.function(lambda x: Sg(20, x), -PI, PI, n=700, color="series2", width=0.8, dash="dashed")
    left.segment((-PI, -1), (0, -1), color="series1", width=1.2)
    left.segment((0, 1), (PI, 1), color="series1", width=1.2)
    left.segment((A, 1), (B, 1), color="series2", width=1.2)
    left.label((-1.6, -1), "w", pos="below", size="footnotesize", color="series1", gap=4)
    left.label((-1.6, 0), "g", pos="above", size="footnotesize", color="series2", gap=3)
    left.caption = "$w$, $g$, $S_{20} w$ and $S_{20} g$"
    right.function(lambda x: diff(20, x), -PI, PI, n=700, color="series1", width=0.8, dash="dashed")
    right.function(lambda x: diff(80, x), -PI, PI, n=1400, color="series2", width=0.8)
    right.label((-1.6, -1), "N = 80", pos="above", size="scriptsize", color="series2", gap=6)
    right.caption = "$S_N w - S_N g$ for $N = 20$ and $80$"
