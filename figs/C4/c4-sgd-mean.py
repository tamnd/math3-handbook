"""C4, Chapter 11, fig:sgd-mean. SGD on f(x) = (1/n) sum (1/2)(x - a_i)^2 with the steps 1/(k + 1) and with the
constant step 0.1.

The numbers a_1, ..., a_1000 are Uniform() of the generator SplitMix64 from the seed 1, as MeanData(1000, 1) in
examples/C4/stochastic. Their mean is abar = -0.0362309 and their variance sigma^2 = (1/n) sum (a_i - abar)^2 is
0.328754. Both runs start at x_0 = 3 and use the same indices i_0, i_1, ... of Rand(1); the first is 566, with
a_566 = -0.964528. With alpha_k = 1/(k + 1) the first step lands on x_1 = a_566, and x_k is the mean of the k numbers
drawn so far (prop:sgd-mean-example): x_100 = -0.0211038. With alpha = 0.1 the run forgets x_0 slowly, x_1 = 2.60355,
and then moves around abar; the noise floor alpha sigma^2/(2 - alpha) is 0.0173028, a standard deviation of 0.13154.
The program checks these numbers and that the first run equals the running mean to 1e-12, as TestRunningMean does."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

from _c4sgd import Rand, mean_data

A, ABAR, S2 = mean_data(1000, 1)
FLOOR = 0.1 * S2 / (2 - 0.1)
K = 100
r = Rand(1)
X, Y, IDX = [3.0], [3.0], []
for k in range(K):
    i = r.intn(1000)
    IDX.append(i)
    X.append(X[-1] - (X[-1] - A[i]) / (k + 1))
    Y.append(Y[-1] - 0.1 * (Y[-1] - A[i]))

assert abs(ABAR + 0.0362309) < 1e-7 and abs(S2 - 0.328754) < 1e-6
assert IDX[0] == 566 and abs(A[566] + 0.964528) < 1e-6 and X[1] == A[566] and abs(Y[1] - 2.60355) < 1e-5
assert all(abs(X[k] - float(np.mean(A[IDX[:k]]))) < 1e-12 for k in range(1, K + 1))
assert abs(X[K] + 0.0211038) < 1e-7 and abs(FLOOR - 0.0173028) < 1e-7 and abs(math.sqrt(FLOOR) - 0.13154) < 1e-5

S = 20.0  # k on the axis is k / S

ALT = ("A plot of two runs of SGD against the step k from 0 to 100, both from x_0 = 3, with a horizontal line at the "
       "mean -0.036 and two dashed lines 0.13 above and below it. The run with the steps 1/(k + 1) jumps to -0.96 at "
       "the first step and then settles on the mean, as a running mean does. The run with the constant step 0.1 "
       "falls from 3 along a curve, reaches the band near k = 30, and then moves up and down around the mean, mostly "
       "inside the band.")


@figure("c4-sgd-mean", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def mean(c):
    c.view(-0.4, 5.9, -1.4, 3.5)
    c.axes(0, 5, -1, 3, xlabel="k", ylabel="", origin=(0, -1), zero="", over=0.3,
           xticks=[0, 1, 2, 3, 4, 5], xticklabels=["0", "20", "40", "60", "80", "100"],
           yticks=[-1, 0, 1, 2, 3])
    c.segment((0, ABAR), (5, ABAR), color="muted", width=0.5)
    sd = math.sqrt(FLOOR)
    for s in (-sd, sd):
        c.segment((0, ABAR + s), (5, ABAR + s), color="muted", width=0.4, dash="dashed")
    c.curve([(k / S, y) for k, y in enumerate(Y)], color="series2", width=1.0)
    c.curve([(k / S, x) for k, x in enumerate(X)], color="series1", width=1.0)
    c.label((5, ABAR), r"\bar a", pos="right")
    c.label((0.9, 1.4), r"\alpha = 0.1", pos="right", color="series2")
    c.label((0.1, -0.8), r"\alpha_k = 1/(k+1)", pos="right", color="series1")
