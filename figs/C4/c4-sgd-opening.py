"""C4, Chapter 11, fig:sgd-opening. Gradient descent against stochastic gradient descent on a least squares problem
with 1000 rows.

The problem is RandomLeastSquares(1000, 10, 1) of examples/C4/stochastic: the entries a_ij = Uniform()/(1 + j/3) of
the generator SplitMix64 from the seed 1, then b = A x° + 0.5 e with x° the vector of ones. The function is
f(x) = (1/1000) sum_i (1/2)(<a_i, x> - b_i)^2, with L = 0.340942, mu = 0.0208277, so kappa = 16.370, and
f* = 0.0407933. From x_0 = 0, where f(x_0) - f* = 0.481904, gradient descent with the step 1/L takes one pass over the
rows for each step: the gap is 0.155739 after one pass, first falls below 10^-3 after 25 passes, and is 2.828 10^-5
after 50 passes. SGD with the constant step 0.1 and the indices of Rand(1) takes 1000 steps in each pass: the gap
first falls below 10^-2 at step 345, is 4.20 10^-3 after one pass, and stays between 2.6 10^-4 and 6.5 10^-3 at the
ends of the passes 5 to 50. The program checks these numbers, as TestOpening does."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

from _c4sgd import Rand, least_squares, ls_solution, ls_value, scales

A, B = least_squares(1000, scales(10), [1.0] * 10, 0.5, 1)
XS, H, FSTAR = ls_solution(A, B)
EV = np.linalg.eigvalsh(H)
L, MU = float(EV[-1]), float(EV[0])
N, P = 1000, 50

GD, x = [], np.zeros(10)
for _ in range(P + 1):
    GD.append(ls_value(A, B, x) - FSTAR)
    x = x - (A.T @ (A @ x - B) / N) / L

SG, ENDS, x, r, first = [], [], np.zeros(10), Rand(1), None
for k in range(P * N + 1):
    if k % 20 == 0 or k % N == 0:
        g = ls_value(A, B, x) - FSTAR
        if k % 20 == 0:
            SG.append((k / N, g))
        if k % N == 0:
            ENDS.append(g)
    if first is None and ls_value(A, B, x) - FSTAR <= 1e-2:
        first = k
    i = r.intn(N)
    x = x - 0.1 * A[i] * (A[i] @ x - B[i])

assert abs(L - 0.340942) < 1e-6 and abs(MU - 0.0208277) < 1e-7 and abs(L / MU - 16.370) < 1e-3
assert abs(FSTAR - 0.0407933) < 1e-7 and abs(GD[0] - 0.481904) < 1e-6 and abs(GD[1] - 0.155739) < 1e-6
assert next(k for k, v in enumerate(GD) if v <= 1e-3) == 25 and abs(GD[50] - 2.828e-5) < 1e-8
assert first == 345 and abs(ENDS[1] - 4.20e-3) < 1e-5
assert all(2.6e-4 <= v <= 6.5e-3 for v in ENDS[5:])

Y0, Y1 = -6.0, 0.0
S = 10.0  # passes on the axis are passes / S

ALT = ("A plot of the gap f(x) - f* on a logarithmic scale from 10^-6 to 1 against the number of passes over the 1000 "
       "rows, from 0 to 50. The curve of gradient descent falls along a straight line, from 0.48 to 10^-3 after 25 "
       "passes and to 3 10^-5 after 50. The curve of SGD falls to about 10^-2 within the first pass and then jumps "
       "up and down between about 10^-4 and 10^-2 without a trend.")


@figure("c4-sgd-opening", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def opening(c):
    c.view(-0.4, 5.9, Y0 - 1.0, Y1 + 0.6)
    c.axes(0, 5, Y0, Y1, xlabel=r"\text{passes}", ylabel="", origin=(0, Y0), zero="", over=0.3,
           xticks=[0, 1, 2, 3, 4, 5], xticklabels=["0", "10", "20", "30", "40", "50"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    c.curve([(p / S, math.log10(g)) for p, g in SG], color="series2", width=0.5)
    c.curve([(k / S, math.log10(g)) for k, g in enumerate(GD)], color="series1", width=1.2)
    c.label((3.2, math.log10(GD[32])), r"\text{gradient descent}", pos="below left", color="series1")
    c.label((3.6, -1.6), r"\text{SGD}", pos="above", color="series2")
