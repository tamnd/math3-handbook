"""N1, Chapter 14, fig:fs-m-test. The partial sums of the series of x^k/k^2 on [-1, 1], and the bound of the M-test.

(a) The partial sums s_1, s_2 and s_4 of the series of x^k/k^2 (k >= 1) and its sum f, drawn from 4000 terms. (b) The
uniform error ||f - s_n|| for n = 1, ..., 10 (dots) and the bound 1/n of the M-test (hollow dots). Since
|x^k/k^2| <= 1/k^2 on [-1, 1], the error is at most the tail sum of 1/k^2 over k > n, and this tail is below 1/n,
because 1/k^2 < 1/(k - 1) - 1/k. The largest error is at x = 1, where all terms are positive. The program checks the
tails and that the error on a grid is largest at x = 1.
"""

import math

from mhb.figlib import FULL, figure, style


def s(n, x):
    return sum(x ** k / k ** 2 for k in range(1, n + 1))


TOTAL = math.pi ** 2 / 6
TAIL = [TOTAL - s(n, 1.0) for n in range(1, 11)]
assert all(t < 1 / n for n, t in enumerate(TAIL, start=1))
assert abs(TAIL[0] - 0.6449) < 1e-4 and abs(TAIL[3] - 0.2213) < 1e-4
GRID = [-1 + i / 100 for i in range(201)]
for n in (1, 2, 4):
    errs = [abs(s(4000, x) - s(n, x)) for x in GRID]
    assert max(errs) == errs[-1] and abs(errs[-1] - TAIL[n - 1]) < 1e-3


@figure("n1-m-test", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt="Left: three polynomial curves and the curve of the sum on the interval from -1 to 1; they agree near 0 and spread apart near 1. Right: dots for the uniform error of the partial sums against n, all below hollow dots for the bound 1/n.")
def mtest(a, b):
    a.axes(-1.1, 1.1, -0.9, 1.75, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1, 1.64],
           yticklabels=["1", r"\tfrac{\pi^2}{6}"], origin=(0, 0), zero="")
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    for i, n in enumerate((1, 2, 4)):
        a.function(lambda x, n=n: s(n, x), -1, 1, color="accent", dash=style.SERIES_DASH[i + 1])
        a.label((1, s(n, 1)), f"s_{n}", pos="right")
    a.function(lambda x: s(4000, x), -1, 1, n=120, color="ink", width=style.VECTOR)
    a.label((1, TOTAL), "f", pos="right")
    a.caption = r"$s_n$ and the sum $f$"
    b.axes(0, 10.8, 0, 1.1, xlabel="n", ylabel="", xticks=[1, 5, 10], yticks=[0.5, 1])
    for n, t in enumerate(TAIL, start=1):
        b.point((n, 1 / n), hollow=True)
        b.point((n, t), color="accent")
    b.label((2, 0.5), r"\tfrac1n", pos="above right")
    b.label((3, TAIL[2]), r"\|f - s_n\|", pos="below left", size="footnotesize")
    b.caption = r"error and the bound $1/n$"
