"""N12, Chapter 9, fig:mmax-weak-coupling. The bound state of a weak square well in one dimension.

V = -1 on (-1, 1) and 0 outside, so int V = -2. The even bound state of -d^2/dx^2 + lambda V is cos(kx) inside
and cos(k) exp(-kappa(|x| - 1)) outside, with k tan k = kappa and k^2 + kappa^2 = lambda, and its energy is
-kappa^2. (a) V and the bound state for lambda = 0.5, normalized to 1 at 0. (b) E(lambda) = -kappa^2 against lambda
in [0, 1], with the weak coupling value -(lambda^2/4)(int V)^2 = -lambda^2 dashed. The program solves for k by
bisection, checks E(0.01) against -0.99e-4 to two digits, and checks that (E + lambda^2)/lambda^3 stays bounded.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def kappa(lam):
    lo, hi = 0.0, min(math.sqrt(lam), math.pi / 2 - 1e-12)
    for _ in range(200):
        k = (lo + hi) / 2
        if k * math.tan(k) < math.sqrt(lam - k * k):
            lo = k
        else:
            hi = k
    k = (lo + hi) / 2
    return k, math.sqrt(lam - k * k)


def energy(lam):
    return -kappa(lam)[1] ** 2


k, kap = kappa(0.5)
assert abs(k * math.tan(k) - kap) < 1e-12 and abs(k * k + kap * kap - 0.5) < 1e-12
assert abs(energy(0.01) / 1e-4 + 0.99) < 0.005
for lam in (0.001, 0.003, 0.01, 0.03, 0.1):
    assert abs(energy(lam) + lam ** 2) / lam ** 3 < 2
LS = np.linspace(0.002, 1, 300)
ES = [energy(t) for t in LS]
assert all(-t * t <= e < 0 for t, e in zip(LS, ES)) and abs(ES[-1] + 0.4537) < 1e-3


def state(x):
    return math.cos(k * x) if abs(x) <= 1 else math.cos(k) * math.exp(-kap * (abs(x) - 1))


ALT = ("Two panels. Left: the square well, -1 between -1 and 1 and 0 outside, and the bound state for lambda = "
       "0.5, a cosine arch of height 1 inside the well that decays slowly outside it. Right: against lambda from "
       "0 to 1, the energy E(lambda) falling from 0 to about -0.45, and the dashed parabola -lambda^2 just below "
       "it near 0 and falling to -1.")


@figure("n12-mmax-weak-coupling", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def weak(a, b):
    a.axes(-6, 6, -1.2, 1.2, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-1, 1], origin=(-6, 0),
           bare=("x-1", "x1"), over=0.5)
    a.label((-1, 0), "-1", pos="above left", size="footnotesize", gap=2.6)
    a.label((1, 0), "1", pos="above right", size="footnotesize", gap=2.6)
    a.path([(-6, 0), (-1, 0), (-1, -1), (1, -1), (1, 0), (6, 0)], color="series2", width=0.9)
    a.function(state, -6, 6, n=241, color="series1", width=0.9)
    a.label((1, -1), "V", pos="below right", size="scriptsize", color="series2")
    a.label((2.5, state(2.5)), "u", pos="above right", size="scriptsize", color="series1")
    b.axes(0, 1, -1.05, 0.05, xlabel="\\lambda", ylabel="", xticks=[0.5, 1], yticks=[-1, -0.5], over=0.15)
    b.curve(list(zip(LS.tolist(), ES)), color="series1", width=0.9)
    b.function(lambda t: -t * t, 0, 1, n=100, color="muted", width=0.6, dash="dashed")
    b.label((1, ES[-1]), "E(\\lambda)", pos="right", size="scriptsize", color="series1")
    b.label((1, -1), "-\\lambda^2", pos="right", size="scriptsize", color="muted")
    a.caption = r"$V$ and the bound state, $\lambda = 0.5$"
    b.caption = r"$E(\lambda)$ and $-\lambda^2$"
