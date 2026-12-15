"""N1, Chapter 14, fig:fs-bernstein. Bernstein polynomials of f(x) = |x - 1/2| on [0, 1].

(a) f and B_n f for n = 5 (dotted), 20 (dashed) and 80 (solid). Each B_n f is a polynomial of degree n that lies above f, because f is convex.
(b) The errors B_n f - f. Each is largest at x = 1/2, with the values 3/16 = 0.1875, 0.0881 and 0.0445; for even n
the error at 1/2 is C(n, n/2)/2^(n+1), close to 1/sqrt(2 pi n). Four times the degree halves the error. The program
computes B_n f by de Casteljau's algorithm, compares it with the sum of the definition, and checks the errors.
"""

import math

from mhb.figlib import FULL, figure, style

NS = (5, 20, 80)


def f(x):
    return abs(x - 0.5)


def casteljau(c, x):
    b = list(c)
    for r in range(1, len(b)):
        for k in range(len(b) - r):
            b[k] = (1 - x) * b[k] + x * b[k + 1]
    return b[0]


def B(n, x):
    return casteljau([f(k / n) for k in range(n + 1)], x)


GRID = [i / 400 for i in range(401)]
for n in NS:
    assert all(abs(B(n, x) - sum(f(k / n) * math.comb(n, k) * x ** k * (1 - x) ** (n - k) for k in range(n + 1))) < 1e-12
               for x in GRID[::20])
    errs = [B(n, x) - f(x) for x in GRID]
    assert min(errs) >= -1e-12 and max(errs) - errs[200] < 1e-15
assert abs(B(5, 0.5) - 3 / 16) < 1e-15
assert abs(B(20, 0.5) - math.comb(20, 10) / 2 ** 21) < 1e-15 and abs(B(20, 0.5) - 0.0880985) < 1e-7
assert abs(B(80, 0.5) - 0.0444639) < 1e-7


@figure("n1-bernstein", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt="Left: a V-shaped graph with its corner at one half, and three smooth curves above it that come closer to the V as the degree grows. Right: three humps of error centred at one half, of heights about 0.19, 0.09 and 0.04.")
def bern(a, b):
    a.axes(0, 1.1, 0, 0.56, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.25, 0.5],
           xticklabels=[r"\tfrac12", "1"], yticklabels=[r"\tfrac14", r"\tfrac12"])
    a.path([(0, 0.5), (0.5, 0), (1, 0.5)], color="ink", width=style.VECTOR)
    for i, n in enumerate(NS):
        a.function(lambda x, n=n: B(n, x), 0, 1, n=200, color="accent", dash=style.SERIES_DASH[(2 - i)])
    a.label((0.5, B(5, 0.5)), "B_5 f", pos="above", size="footnotesize")
    a.caption = r"$f = |x - \tfrac12|$ and $B_n f$"
    b.axes(0, 1.1, 0, 0.21, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.0445, 0.0881, 0.1875],
           xticklabels=[r"\tfrac12", "1"], yticklabels=["0.044", "0.088", "0.19"], over=0.06)
    for i, n in enumerate(NS):
        b.function(lambda x, n=n: B(n, x) - f(x), 0, 1, n=400, color="accent", dash=style.SERIES_DASH[(2 - i)])
    b.caption = r"the error $B_n f - f$"
