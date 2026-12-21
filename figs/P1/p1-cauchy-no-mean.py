"""P1, Chapter 4, fig:exp-cauchy. The Cauchy law has no mean, and its running means do not settle.

Panel (a): the standard Cauchy density 1/(pi (1 + x^2)) and the standard normal density. Panel (b): the running
means of 10000 samples of each law, drawn with a fixed seed, against log10 n. A Cauchy sample is tan(pi (U - 1/2))
for U uniform on (0, 1). The program checks that the normal running mean stays within 0.06 of 0 after n = 1000,
while the Cauchy running mean is more than 2 away from 0 at some n after 1000.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N = 10000
rng = np.random.default_rng(24)
C = np.tan(np.pi * (rng.random(N) - 0.5))
Z = rng.standard_normal(N)
n = np.arange(1, N + 1)
MC, MZ = np.cumsum(C) / n, np.cumsum(Z) / n
assert np.abs(MZ[999:]).max() < 0.06
assert np.abs(MC[999:]).max() > 2
assert np.abs(MC[9:]).max() < 2.9
IDX = np.unique(np.concatenate([np.arange(10, 100), np.round(np.logspace(2, 4, 900)).astype(int) - 1]))

ALT = ("Two panels. (a) Two bell shaped densities centred at 0: the Cauchy density is lower in the middle and much "
       "higher far out than the normal density. (b) Two running means against the logarithm of n from 10 to 10000. "
       "The normal one settles on 0. The Cauchy one jumps up and down, and it is far from 0 after 1000 samples.")


def cauchy(x):
    return 1 / (math.pi * (1 + x * x))


def normal(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


@figure("p1-cauchy-no-mean", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def cauchy_no_mean(a, b):
    a.axes(-6, 6, 0, 0.45, xlabel="x", ylabel="", xticks=[-6, -3, 3, 6], yticks=[0.2, 0.4], origin=(0, 0), halo=True)
    a.function(normal, -6, 6, color="muted", width=style.VECTOR)
    a.function(cauchy, -6, 6, color="accent", width=style.CURVE)
    a.label((2.2, normal(2.2)), r"\text{normal}", pos="above right", size="scriptsize", color="muted")
    a.label((-3.5, cauchy(-3.5)), r"\text{Cauchy}", pos="above", size="scriptsize")
    a.caption = "two densities"
    x = np.log10(IDX + 1)
    b.axes(1, 4, -3, 3, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3], yticks=[-2, 0, 2], origin=(1, -3),
           zero="", halo=True)
    b.helper((1, 0), (4, 0))
    b.curve(list(zip(x, MZ[IDX])), color="muted", width=style.VECTOR)
    b.curve(list(zip(x, MC[IDX])), color="accent", width=style.VECTOR)
    b.caption = "running means"
