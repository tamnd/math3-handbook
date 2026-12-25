"""N12, Chapter 11, fig:trid-opening. The heat trace of the square of side pi and its first terms.

The Dirichlet eigenvalues of the square of side pi are j^2 + k^2 with j, k >= 1, so its heat trace is S(t)^2 with
S(t) = sum_k exp(-t k^2). By the theta identity S(t) = a(t) + e(t) with a = sqrt(pi/t)/2 - 1/2 and
e = sqrt(pi/t) sum_{j >= 1} exp(-pi^2 j^2 / t), so the trace is a^2 + r with r = 2 a e + e^2, and a^2 is the sum of
the three terms pi/(4t) - sqrt(pi/t)/2 + 1/4. (a) The trace and the sums of one, two and three terms. (b) log10 of
the errors of the three sums; r is computed from e, so it is exact far below the rounding of the trace. The program
checks the theta identity against the direct sum, the bound 0 < r <= (2 pi/t) exp(-pi^2/t), and the values quoted in
the caption.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def direct(t):
    k = np.arange(1, 400)
    return float(np.sum(np.exp(-t * k * k))) ** 2


def parts(t):
    a = math.sqrt(math.pi / t) / 2 - 0.5
    e = math.sqrt(math.pi / t) * sum(math.exp(-math.pi ** 2 * j * j / t) for j in range(1, 6))
    return a, e


def terms(t, m):
    s = [math.pi / (4 * t), -math.sqrt(math.pi / t) / 2, 0.25]
    return sum(s[:m])


TS = np.linspace(0.05, 1.0, 96)
for t in TS:
    a, e = parts(t)
    assert math.isclose(direct(t), (a + e) ** 2, rel_tol=1e-13)
    assert math.isclose(a * a, terms(t, 3), rel_tol=1e-13)
    r = 2 * a * e + e * e
    assert 0 < r <= 2 * math.pi / t * math.exp(-math.pi ** 2 / t)
R = {t: (lambda a, e: 2 * a * e + e * e)(*parts(t)) for t in TS}
assert 7e-5 < R[TS[-1]] < 7.2e-5
assert all(R[t] < 1e-15 for t in TS if t < 0.2)

ALT = ("Two panels. Left: a decreasing curve, the heat trace of the square, for t from 0.2 to 1, with three "
       "dashed curves: the first term lies well above it, the sum of two terms 1/4 below it, and the sum of "
       "three terms on top of it. Right: the base-10 logarithms of the three errors; the first two stay between "
       "-1 and 1, the third falls from about -4 at t = 1 to below -40 at t = 0.1.")


@figure("n12-trid-opening", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def opening(a, b):
    a.axes(0, 1.05, -0.5, 4, xlabel="t", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0, 1, 2, 3, 4],
           origin=(0, -0.5), over=0.05)
    a.function(direct, 0.2, 1.0, color="series4")
    cols = ("series1", "series2", "series3")
    for m in (1, 2, 3):
        a.function(lambda t, m=m: terms(t, m), 0.2, 1.0, color=cols[m - 1], dash="dashed", width=0.6)
        a.label((0.35, terms(0.35, m)), f"{m}", pos="below" if m == 2 else "above", size="scriptsize",
                color=cols[m - 1])
    b.axes(0, 1.05, -45, 5, xlabel="t", ylabel="\\log_{10} \\mathrm{error}", xticks=[0.25, 0.5, 0.75, 1],
           yticks=[-40, -30, -20, -10, 0], origin=(0, -45), over=0.05)
    for m in (1, 2):
        pts = [(t, math.log10(abs(direct(t) - terms(t, m)))) for t in TS]
        b.curve(pts, color=cols[m - 1], width=0.6)
    pts = [(t, math.log10(R[t])) for t in TS if t >= 0.1]
    b.curve(pts, color=cols[2], width=0.6)
    a.caption = r"the trace and its first terms"
    b.caption = r"$\log_{10}$ of the errors"
