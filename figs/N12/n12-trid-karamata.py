"""N12, Chapter 11, fig:trid-karamata. Weyl's law and the heat trace for the unit disk.

The Dirichlet eigenvalues of the unit disk are j_{m,k}^2, where j_{m,k} is the k-th positive zero of the Bessel
function J_m, with multiplicity 1 for m = 0 and 2 for m >= 1. J_m(x) = (1/2 pi) int cos(m s - x sin s) ds over a
period is computed by the trapezoid rule with 512 points, which is exact to rounding for x + m < 200, and the zeros
by a scan with step 0.05 and bisection. (a) N(lambda) = #{k : lambda_k < lambda} with lambda/4 and
lambda/4 - sqrt(lambda)/2. (b) 4 pi t tr exp(t Delta) with pi and pi - pi sqrt(pi t). The program checks j_{0,1} and
j_{1,1}, the counts N(100) = 21 and N(400) of the scan against a count by sign changes of a finer scan, and that the
heat trace agrees with pi/(4 pi t) - 2 pi/(8 sqrt(pi t)) + 1/6 to within 0.01 t^(1/2) / t.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

XMAX = 56.0
SS = np.linspace(0, 2 * math.pi, 513)[:-1]


def bessel(m, x):
    x = np.atleast_1d(np.asarray(x, float))
    return np.mean(np.cos(m * SS[None, :] - x[:, None] * np.sin(SS)[None, :]), axis=1)


def zeros(m, xmax=XMAX, h=0.05):
    xs = np.arange(max(m, 0.5), xmax, h)
    v = bessel(m, xs)
    i = np.nonzero(v[:-1] * v[1:] < 0)[0]
    a, b = xs[i], xs[i + 1]
    fa = bessel(m, a)
    for _ in range(50):
        c = (a + b) / 2
        fc = bessel(m, c)
        left = fa * fc <= 0
        b = np.where(left, c, b)
        a = np.where(left, a, c)
        fa = np.where(left, fa, fc)
    return (a + b) / 2


EIG = []
for m in range(0, int(XMAX) + 1):
    z = zeros(m)
    EIG += list(z ** 2) * (1 if m == 0 else 2)
EIG = np.sort(np.array(EIG))


def N(lam):
    return int(np.sum(EIG < lam))


def Z(t):
    return float(np.sum(np.exp(-t * EIG)))


assert math.isclose(math.sqrt(EIG[0]), 2.404825557695773, rel_tol=1e-10)
assert math.isclose(math.sqrt(EIG[1]), 3.831705970207512, rel_tol=1e-10)
assert N(100) == 21
assert N(400) == sum(int(np.sum(np.diff(np.sign(bessel(m, np.arange(max(m, 0.5), 20, 0.005)))) != 0))
                     * (1 if m == 0 else 2) for m in range(0, 21))
assert EIG[-1] < XMAX ** 2 and N(3000) > 700
TS = np.linspace(0.01, 0.2, 77)
for t in TS:
    three = math.pi / (4 * math.pi * t) - 2 * math.pi / (8 * math.sqrt(math.pi * t)) + 1 / 6
    assert abs(Z(t) - three) < 0.01 * math.sqrt(t) / t

ALT = ("Two panels. Left: a staircase N(lambda) for lambda from 0 to 400, rising to about 90, below the dashed "
       "line lambda/4 and close to the dotted curve lambda/4 - sqrt(lambda)/2, which it crosses many times. Right: "
       "for t from 0.01 to 0.2, a decreasing curve from about 2.6 to about 1.1, with a dotted level line at pi and a "
       "dashed curve pi - pi sqrt(pi t), which starts at pi and stays below the solid one.")


@figure("n12-trid-karamata", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def karamata(a, b):
    a.axes(0, 420, 0, 105, xlabel="\\lambda", ylabel="", xticks=[100, 200, 300, 400], yticks=[25, 50, 75, 100],
           over=10)
    steps = []
    last = 0.0
    count = 0
    for lam in EIG[EIG < 400]:
        steps += [(last, count), (float(lam), count)]
        count += 1
        last = float(lam)
    steps += [(last, count), (400.0, count)]
    a.curve(steps, color="series1", width=0.5)
    a.function(lambda x: x / 4, 0, 400, color="series2", dash="dashed", width=0.6)
    a.function(lambda x: x / 4 - math.sqrt(x) / 2, 0, 400, color="series3", dash="dotted", width=1.2)
    b.axes(0, 0.21, 0, 3.4, xlabel="t", ylabel="", xticks=[0.05, 0.1, 0.15, 0.2], yticks=[1, 2, 3], over=0.01)
    b.curve([(t, 4 * math.pi * t * Z(t)) for t in TS], color="series1")
    b.function(lambda t: math.pi - math.pi * math.sqrt(math.pi * t), 0, 0.2, color="series2", dash="dashed",
               width=0.6)
    b.segment((0, math.pi), (0.2, math.pi), color="muted", dash="dotted", width=0.5)
    b.label((0.2, math.pi), "\\pi", pos="right", size="scriptsize")
    a.caption = r"$N(\lambda)$ for the disk"
    b.caption = r"$4\pi t \operatorname{tr} e^{t\Delta}$"
