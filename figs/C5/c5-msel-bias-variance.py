"""C5, Chapter 6, fig:msel-bias-variance. Simulated data: 50 points x uniform on [-1, 1] (seed 2) and responses
f(x) + noise with f(x) = e^x cos 4x and the noise standard deviation 0.5. Left, one simulated response (seed 3) with
the truth f and the fit of degree 5. Right, the squared bias, the variance and their sum for the least squares
polynomial of degree 0 to 12, averaged over 201 equally spaced points of [-1, 1], computed exactly, on a logarithmic
scale. The program checks the numbers that the text quotes: the sum is least at degree 5, 0.040 (squared bias
0.0019, variance 0.038); at degree 0 the squared bias is 1.02 and at degree 12 the variance is 0.399."""

import math

import numpy as np

from _jll import Rng
from _linm import powers
from _msel import SIM_DEGREES, SIM_SIGMA, lsq, pieces, poly_bias_var, simulated, truth
from mhb.figlib import FULL, figure

BV = np.array([poly_bias_var(d) for d in SIM_DEGREES])
B2, VA = BV[:, 0], BV[:, 1]
TOT = B2 + VA
k = int(np.argmin(TOT))
assert k == 5 and round(TOT[k], 3) == 0.040 and round(B2[k], 4) == 0.0019 and round(VA[k], 3) == 0.038
assert round(B2[0], 2) == 1.02 and round(VA[-1], 3) == 0.399
assert np.all(np.diff(VA) > 0) and B2[7:].max() < 1e-5
X, FX, _ = simulated()
Y = FX + SIM_SIGMA * Rng(3).normals(len(X))
B5 = lsq(powers(X, 5), Y)
G = np.linspace(-1, 1, 201)
assert abs(Y).max() < 3 and round(truth(G).min(), 1) == -2.3 and round(G[np.argmin(truth(G))], 1) == 0.8

ALT = ("Two panels. Left: 50 simulated points with x from -1 to 1, the true curve e^x cos 4x dashed, which dips to "
       "-2.3 near x = 0.8, and the fitted polynomial of degree 5 close to it. Right, on a logarithmic scale against "
       "the degree from 0 to 12: the squared bias falls from 1.02 to below 10^-3 by degree 7, the variance rises "
       "from 0.005 to 0.399, and their sum is least at degree 5, 0.040.")


@figure("c5-msel-bias-variance", size=(FULL, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def bias_variance(a, b):
    a.axes(-1, 1, -3, 3, xlabel="x", ylabel="y", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-2, 0, 2],
           origin=(-1, -3), zero="", over=0.1)
    for x, y in zip(X, Y):
        a.point((x, y), color="muted", r=1.0)
    a.curve(list(zip(G, truth(G))), color="series1", width=0.8, dash="dashed")
    a.curve(list(zip(G, powers(G, 5) @ B5)), color="series2", width=1.0)
    a.text((-0.95, 2.6), "truth", pos="right", color="series1", size="footnotesize")
    a.text((-0.95, 2.0), "degree 5", pos="right", color="series2", size="footnotesize")
    lo, hi = -3, 0.1
    b.axes(0, 12.5, lo, hi, xlabel=r"\text{degree}", ylabel="", xticks=[0, 2, 4, 6, 8, 10, 12],
           yticks=[-3, -2, -1, 0], yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(0, lo), zero="",
           over=0.3)
    for v, col in ((B2, "series1"), (VA, "series2"), (TOT, "series3")):
        for p in pieces(SIM_DEGREES, np.log10(np.maximum(v, 1e-30)), lo, hi):
            b.path(p, color=col, width=1.0)
    b.point((k, math.log10(TOT[k])), color="series3", r=1.8)
    b.text((5.3, -2.5), "bias squared", pos="right", color="series1", size="footnotesize")
    b.text((9.5, -1.5), "variance", pos="below", color="series2", size="footnotesize")
    b.text((5, -1.0), "sum", pos="above", color="series3", size="footnotesize")
