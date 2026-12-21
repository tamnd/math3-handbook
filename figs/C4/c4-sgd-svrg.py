"""C4, Chapter 11, fig:sgd-svrg. SGD, SVRG and gradient descent on a logistic regression with 1000 samples.

The problem is RandomLogistic(1000, 10, 2) of examples/C4/stochastic: a_ij = Uniform()/(1 + j/3) from the seed 2, then
y_i = sign(<a_i, w°> + 0.5 Uniform()) with w° the vector of ones (489 labels are +1). The function is
f(x) = (1/n) sum log(1 + exp(-y_i <a_i, x>)) + (lam/2) ||x||^2 with lam = 10^-3, so mu >= 10^-3. Its constants are
L = ||A||^2/(4n) + lam = 0.0839408 for f and Lmax = max ||a_i||^2/4 + lam = 0.551775 for the f_i. Newton's method
gives f* = 0.2943174 and ||x*|| = 9.91311. From x_0 = 0, gradient descent with the step 1/L uses one pass for each
step and reaches f - f* <= 10^-4 after 87 passes and 10^-8 after 222. SVRG with the step 1/(10 Lmax) and epochs of
m = 2n steps (indices of Rand(3)) uses n + 2m = 5n gradients, five passes, for each epoch; it reaches 10^-4 after 15
passes, 10^-8 after 40, and 6.94 10^-13 after 60. SGD with the constant step 0.1 and the indices of Rand(3) stays
between 2.0 10^-4 and 8.1 10^-3 after pass 5. The program checks these numbers, as TestSVRGLogistic does."""

import math

from mhb.figlib import WIDE, figure

from _c4sgd import LogReg, first_pass, gd_passes, logistic, scales, sgd_passes, svrg

A, Y = logistic(1000, scales(10), [1.0] * 10, 0.5, 2)
P = LogReg(A, Y, 1e-3)
XS = P.solve()
FSTAR = P.value(XS)
L, LMAX = P.smooth()
GD = gd_passes(P, [0.0] * 10, L, 230)
SV = svrg(P, [0.0] * 10, 1 / (10 * LMAX), 2000, 12, 3)
SG = sgd_passes(P, [0.0] * 10, 0.1, 100, 3)
GDP = list(enumerate(GD))

assert int((Y > 0).sum()) == 489 and abs(L - 0.0839408) < 1e-7 and abs(LMAX - 0.551775) < 1e-6
assert abs(FSTAR - 0.2943174) < 1e-7 and abs(math.sqrt(XS @ XS) - 9.91311) < 1e-5
assert first_pass(GDP, FSTAR, 1e-4) == 87 and first_pass(GDP, FSTAR, 1e-8) == 222
assert first_pass(SV, FSTAR, 1e-4) == 15 and first_pass(SV, FSTAR, 1e-8) == 40
assert SV[-1][0] == 60 and abs(SV[-1][1] - FSTAR - 6.94e-13) < 2e-15
assert all(2.0e-4 <= v - FSTAR <= 8.1e-3 for v in SG[5:])

Y0, Y1 = -12.0, 0.0
S = 20.0  # passes on the axis are passes / S

ALT = ("A plot of the gap f - f* on a logarithmic scale from 10^-12 to 1 against the number of passes over the data, "
       "from 0 to 100. The SGD curve falls to about 10^-3 in a few passes and then jumps up and down without a "
       "trend. The curve of gradient descent falls along a slow line and is near 4 10^-5 after 100 passes. The SVRG "
       "curve, with a dot at the end of each epoch of five passes, falls along a steep line and reaches 7 10^-13 "
       "after 60 passes. A dotted line marks the level 10^-8.")


@figure("c4-sgd-svrg", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def svrg_plot(c):
    c.view(-0.3, 5.9, Y0 - 1.2, Y1 + 0.6)
    c.axes(0, 5, Y0, Y1, xlabel=r"\text{passes}", ylabel="", origin=(0, Y0), zero="", over=0.3,
           xticks=[0, 1, 2, 3, 4, 5], xticklabels=["0", "20", "40", "60", "80", "100"],
           yticks=[-12, -9, -6, -3, 0], yticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"])
    c.segment((0, -8), (5, -8), color="muted", width=0.4, dash="dotted")
    c.curve([(k / S, math.log10(v - FSTAR)) for k, v in enumerate(SG)], color="series2", width=0.8)
    c.curve([(k / S, math.log10(v - FSTAR)) for k, v in GDP if k <= 100], color="series1", width=1.1)
    c.curve([(p / S, math.log10(v - FSTAR)) for p, v in SV], color="series3", width=1.1)
    for p, v in SV:
        c.point((p / S, math.log10(v - FSTAR)), color="series3", r=1.3)
    c.label((4.2, math.log10(SG[84] - FSTAR) + 0.4), r"\text{SGD}", pos="above", color="series2")
    c.label((4.0, math.log10(GD[80] - FSTAR)), r"\text{gradient descent}", pos="below left", color="series1")
    c.label((2.0, -8.3), r"\text{SVRG}", pos="right", color="series3")
