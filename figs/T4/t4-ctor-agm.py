"""T4, Chapter 8, fig:ctor-agm.

The AGM for the real period of y^2 + y = x^3 - x. Left: a_n (falling) and b_n (rising) for n = 0, ..., 4, from
a_0 = sqrt(e1 - e3) = 1.3945 and b_0 = sqrt(e1 - e2) = 0.7536, meeting at M = 1.0494859. Right: log10 of the gap
a_n - b_n, which is about 0.64, 0.049, 2.8e-4, 9.7e-9 and 1.1e-17.

The method: the program finds the roots of 4X^3 - 4X + 1, runs the AGM in exact decimal arithmetic at 40 digits
(floats stop at 1e-16), checks the printed gaps and that 2 pi/M = 5.98691729246, the real period in the text.
"""

import math
from decimal import Decimal, getcontext

from mhb.figlib import FULL, figure

def real_roots(g2, g3):
    p, q = -g2 / 4, -g3 / 4
    r = 2 * math.sqrt(-p / 3)
    th = math.acos(3 * q / (2 * p) * math.sqrt(-3 / p)) / 3
    out = []
    for e in sorted((r * math.cos(th - 2 * math.pi * k / 3) for k in range(3)), reverse=True):
        for _ in range(3):
            e -= (4 * e ** 3 - g2 * e - g3) / (12 * e * e - g2)
        out.append(e)
    return out



getcontext().prec = 40
E1, E2, E3 = real_roots(4, -1)


def root(x):
    """The root x of 4X^3 - 4X + 1 to 40 digits, by Newton from the float."""
    x = Decimal(x)
    for _ in range(6):
        x -= (4 * x ** 3 - 4 * x + 1) / (12 * x * x - 4)
    return x


D1, D2, D3 = root(E1), root(E2), root(E3)
A, B = [(D1 - D3).sqrt()], [(D1 - D2).sqrt()]
for _ in range(4):
    A.append((A[-1] + B[-1]) / 2)
    B.append((A[-2] * B[-1]).sqrt())
GAP = [a - b for a, b in zip(A, B)]
for g, want in zip(GAP, (0.64, 0.049, 2.8e-4, 9.7e-9, 1.1e-17)):
    assert abs(float(g) / want - 1) < 0.05, (g, want)
M = float(A[4])
assert abs(M - 1.0494859040542613) < 1e-15
assert abs(2 * math.pi / M - 5.98691729246) < 1e-10
LOG = [math.log10(float(g)) for g in GAP]

ALT = ("Two panels. Left: two sequences of five dots joined by lines over n = 0 to 4; the upper one falls from "
       "1.39, the lower one rises from 0.75, and they meet at a dashed horizontal line M near 1.05. Right: the "
       "base 10 logarithm of the gap between them, five dots falling from about 10^0 to about 10^-17, faster at "
       "each step.")


@figure("t4-ctor-agm", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def agm_fig(a, b):
    a.view(-0.6, 4.9, 0.6, 1.55)
    a.axes(0, 4.4, 0.7, 1.45, xlabel="n", ylabel="", xticks=(0, 1, 2, 3, 4), yticks=(0.8, 1.0, 1.2, 1.4),
           yticklabels=("0.8", "1.0", "1.2", "1.4"), origin=(0, 0.7), zero="", over=0.08)
    a.helper((0, M), (4.4, M))
    a.label((4.4, M), "M", pos="right")
    pa = [(n, float(x)) for n, x in enumerate(A)]
    pb = [(n, float(x)) for n, x in enumerate(B)]
    a.path(pa, color="series1")
    a.path(pb, color="series2", dash="dashed")
    for p in pa:
        a.point(p, color="series1")
    for p in pb:
        a.point(p, color="series2")
    a.label(pa[0], "a_n", pos="right", gap=4)
    a.label(pb[0], "b_n", pos="right", gap=4)
    a.caption = r"$a_n$ and $b_n$"
    b.view(-0.6, 4.9, -19.5, 2.2)
    b.axes(0, 4.4, -18, 1, xlabel="n", ylabel="", xticks=(0, 1, 2, 3, 4), yticks=(0, -5, -10, -15),
           yticklabels=("10^{0}", "10^{-5}", "10^{-10}", "10^{-15}"), origin=(0, -18), zero="", over=0.08)
    pts = [(n, y) for n, y in enumerate(LOG)]
    b.path(pts, color="series3")
    for p in pts:
        b.point(p, color="series3")
    b.caption = r"$a_n - b_n$, logarithmic"
