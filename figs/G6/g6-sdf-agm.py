"""G6, Chapter 3, fig:sdf-agm. The real period of y^2 = x^3 - x by the arithmetic-geometric mean.

(a) The real points: the oval over [-1, 0], and the branch over [1, 1.75], in the accent colour, which closes up at
infinity. (b) The means a_n (dots) and b_n (circles) from a_0 = sqrt 2 and b_0 = 1 for n = 0 to 3; the dashed line is
at M = 1.19814. (c) The gap a_n - b_n on a logarithmic scale for n = 0 to 3. The program checks the means against the
ten decimals of the text, the period 2 pi / M = 5.2441151086 against a midpoint rule for the integral, and that the
gap g_{n+1} is close to g_n^2 / (8 M), so that the number of correct digits about doubles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AN, BN = [math.sqrt(2)], [1.0]
for _ in range(4):
    AN.append((AN[-1] + BN[-1]) / 2)
    BN.append(math.sqrt(AN[-2] * BN[-1]))
M = AN[4]
assert [round(v, 10) for v in AN[:4]] == [1.4142135624, 1.2071067812, 1.1981569481, 1.1981402348]
assert [round(v, 10) for v in BN[:4]] == [1.0, 1.1892071150, 1.1981235215, 1.1981402347]
N = 64      # the integral from 1 to infinity of dx/sqrt(x^3 - x), with x = 1 + tan(s)^2
I = sum(2 / math.sqrt(1 + math.cos((k + 0.5) * math.pi / 2 / N) ** 2) for k in range(N)) * math.pi / 2 / N
assert abs(2 * I - 2 * math.pi / M) < 1e-12 and abs(2 * I - 5.2441151086) < 1e-10
GAP = [AN[k] - BN[k] for k in range(4)]
assert all(abs(GAP[k + 1] / (GAP[k] ** 2 / (8 * M)) - 1) < 0.05 for k in range(3))

ALT = ("Three panels. (a) The curve y squared equals x cubed minus x: an oval between -1 and 0 and, in the accent "
       "colour, a branch that starts at 1 and opens to the right. (b) Dots for a n fall from 1.41 and circles for b "
       "n rise from 1; from n = 2 on both lie on the dashed line at M. (c) The gap a n minus b n on a logarithmic "
       "scale falls faster and faster, from 0.4 at n = 0 to about 10 to the minus 10 at n = 3.")


@figure("g6-sdf-agm", size=(FULL * 0.95, 2.0), panels=3, share=False, alt=ALT)
def plot(a, b, c):
    f = lambda x: math.sqrt(max(x ** 3 - x, 0))
    a.axes(-1.35, 1.95, -1.9, 1.9, xticks=(), yticks=(), over=0.2)
    xs = -0.5 - 0.5 * np.cos(np.linspace(0, math.pi, 90))
    a.path([(x, f(x)) for x in xs] + [(x, -f(x)) for x in xs[::-1]], color="ink", width=1.0, closed=True)
    ys = np.linspace(0, 1, 90) ** 2
    up = [(1 + 0.75 * t, f(1 + 0.75 * t)) for t in ys]
    a.path([(x, -y) for x, y in up[::-1]] + up, color="accent", width=1.4)
    a.label((1, 0), "1", pos="below left", size="footnotesize")
    a.label((-1, 0), "-1", pos="below left", size="footnotesize")

    sy = 7.0                                        # panel (b): height (value - 0.95) * sy
    h = lambda v: (v - 0.95) * sy
    b.axes(0, 3.2, 0, h(1.45), xlabel="n", ylabel="", xticks=(1, 2, 3), yticks=[h(1.0), h(1.2), h(1.4)],
           yticklabels=["1", "1.2", "1.4"], over=0.3)
    b.label((0, 0), "0", pos="below", size="footnotesize")
    b.path([(0, h(M)), (3.2, h(M))], color="muted", width=0.5, dash="dashed")
    b.path([(k, h(AN[k])) for k in range(4)], color="ink", width=0.5)
    b.path([(k, h(BN[k])) for k in range(4)], color="accent", width=0.5)
    for k in range(4):
        b.point((k, h(BN[k])), r=2.4, hollow=True, color="accent")
        b.point((k, h(AN[k])), r=1.6)
    b.label((0.5, h((AN[0] + AN[1]) / 2)), "a_n", pos="above right", size="footnotesize")
    b.label((0.5, h((BN[0] + BN[1]) / 2)), "b_n", pos="below right", size="footnotesize")

    sz = 0.35                                       # panel (c): height (log10 of the gap + 11) * sz
    g = lambda e: (e + 11) * sz
    c.axes(0, 3.2, 0, g(0), xlabel="n", ylabel="a_n - b_n", xticks=(1, 2, 3), yticks=[g(-10), g(-5), g(0)],
           yticklabels=["10^{-10}", "10^{-5}", "1"], over=0.3)
    c.label((0, 0), "0", pos="below", size="footnotesize")
    pts = [(k, g(math.log10(GAP[k]))) for k in range(4)]
    c.path(pts, color="accent", width=0.8)
    for p in pts:
        c.point(p, r=1.8)
