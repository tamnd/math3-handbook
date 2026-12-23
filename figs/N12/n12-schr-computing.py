"""N12, Chapter 10, fig:schr-computing. The error of the finite difference eigenvalues of hydrogen.

The errors E_h + 1/(4n^2) of the eigenvalues of the radial matrix of alg:schr-radial-eigen for l = 0 and R = 200,
for n = 1, 2, 3 and the steps h = 0.2, 0.1, 0.05, 0.025, 0.0125, on log scales; the data were computed with
RadialEigenvalues of examples/N12/schrodinger. The dotted lines are h^2/(64 n^4). The program checks that each error
is within 2 percent of h^2/(64 n^4) and that halving h divides it by 4 up to 1 percent.
"""

import math

from mhb.figlib import FULL, figure

H = [0.2, 0.1, 0.05, 0.025, 0.0125]
ERR = {
    1: [6.2189e-04, 1.5605e-04, 3.9050e-05, 9.7649e-06, 2.4414e-06],
    2: [3.9014e-05, 9.7626e-06, 2.4412e-06, 6.1034e-07, 1.5259e-07],
    3: [7.7118e-06, 1.9287e-06, 4.8224e-07, 1.2056e-07, 3.0142e-08],
}
for n, errs in ERR.items():
    for h, e in zip(H, errs):
        assert abs(e / (h * h / (64 * n ** 4)) - 1) < 0.02
    for e0, e1 in zip(errs, errs[1:]):
        assert abs(e0 / e1 - 4) < 0.04

ALT = ("A log-log plot of the error against the step h from 0.0125 to 0.2. Three rows of five dots, for n = 1, 2 "
       "and 3, each on a straight line of slope 2, the row for n = 1 highest, near 6e-4 at h = 0.2, and the row "
       "for n = 3 lowest, near 3e-8 at h = 0.0125. A dotted line h^2/(64 n^4) runs through each row.")

COLS = ("series1", "series2", "series3")


@figure("n12-schr-computing", size=(FULL, 2.3), panels=1, aspect="auto", alt=ALT)
def computing(a):
    lx = [math.log10(h) for h in H]
    a.axes(-2.0, -0.6, -7.8, -2.9, xlabel="h", ylabel="", xticks=lx,
           xticklabels=["0.2", "0.1", "0.05", "0.025", "0.0125"],
           yticks=[-7, -6, -5, -4, -3], yticklabels=[f"10^{{{k}}}" for k in (-7, -6, -5, -4, -3)],
           origin=(-2.0, -7.8), over=0.08)
    for i, n in enumerate((1, 2, 3)):
        a.function(lambda x, n=n: math.log10(10 ** (2 * x) / (64 * n ** 4)), -1.95, math.log10(0.2), color=COLS[i],
                   width=0.5, dash="dotted")
        for x, e in zip(lx, ERR[n]):
            a.point((x, math.log10(e)), color=COLS[i], r=1.4)
        a.label((lx[0], math.log10(ERR[n][0])), f"n = {n}", pos="right", size="scriptsize", color=COLS[i], gap=4)
