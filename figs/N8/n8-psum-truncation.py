"""N8, Chapter 7, fig:psum-truncation. The error of the truncated sampling series against its bound, for W = 1.

Upper pair: f(x) = sinc(x - 1/2), with |f(n)| = 1/(pi |n - 1/2|). Lower pair: f(x) = sinc(x/2)^2/2, with
f(n) = 2/(pi n)^2 for odd n and 0 for even n other than 0. For N = 1, 3, 9, 27, 81 and 243 the program computes the
largest |f(x) - f_N(x)| on a grid of step 0.05 over |x| <= N + 10, and the bound, the square root of the sum of
f(n)^2 over |n| > N. It checks that every error is below its bound, and that the bounds fall like N^{-1/2} and
N^{-3/2}.
"""

import math

import numpy as np

from mhb.figlib import figure

PI = math.pi
NS = (1, 3, 9, 27, 81, 243)


def upper(x):
    return np.sinc(x - 0.5)


def lower(x):
    return np.sinc(x / 2) ** 2 / 2


def error(f, N):
    x = np.arange(-20 * (N + 10), 20 * (N + 10) + 1) / 20
    n = np.arange(-N, N + 1)
    return float(np.max(np.abs(f(x) - np.sinc(x[:, None] - n[None, :]) @ f(n.astype(float)))))


# the squares of all samples add up to the integral of f^2, which is 1 for the upper function and 1/3 for the lower
def bound(f, total, N):
    return math.sqrt(total - float(np.sum(f(np.arange(-N, N + 1).astype(float)) ** 2)))


UP = [(N, error(upper, N), bound(upper, 1, N)) for N in NS]
LOW = [(N, error(lower, N), bound(lower, 1 / 3, N)) for N in NS]
for rows, slope in ((UP, -0.5), (LOW, -1.5)):
    assert all(0 < e < b for _, e, b in rows)
    got = math.log(rows[-1][2] / rows[-2][2]) / math.log(3)
    assert abs(got - slope) < 0.03, got
assert round(LOW[0][2], 4) == 0.0347 and round(LOW[0][1], 4) == 0.0225


def lg(rows, k):
    return [(math.log10(r[0]), math.log10(r[k])) for r in rows]


ALT = ("A graph with logarithmic scales, N from 1 to 243 across and errors from 1 down to 0.000001. The upper line falls "
       "slowly, with slope -1/2, and the dots of the errors of sinc(x - 1/2) lie under it. The lower line falls three "
       "times as fast, with slope -3/2, and the dots of the errors of the other function lie under it.")


@figure("n8-psum-truncation", size=(4.4, 2.5), aspect="auto", alt=ALT)
def truncation(c):
    c.axes(0, 2.55, -6, 0, xlabel="N", ylabel="", xticks=[0, 1, 2], xticklabels=["1", "10", "100"],
           yticks=[-5, -4, -3, -2, -1, 0], yticklabels=[r"10^{-5}", r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}", "1"],
           origin=(0.0, -6.0), over=0.1, zero="")
    for rows, col, name, pos in ((UP, "series1", r"\operatorname{sinc}(x - \frac12)", "above right"),
                                 (LOW, "series2", r"\frac12 \operatorname{sinc}(\frac x2)^2", "above right")):
        c.polyline(lg(rows, 2), color=col, width=0.9)
        for q in lg(rows, 1):
            c.point(q, r=1.6, color=col)
        c.label(lg(rows, 2)[3], name, pos=pos, size="scriptsize", color=col, gap=4)
