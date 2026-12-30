"""C13, Chapter 4, fig:imps-ess. The ratio ESS_n/n = (sum w_i)^2/(n sum w_i^2) against log10 n, for one run of 10^6
draws from each of the proposals N(0, 2), N(1.5, 1) and N(0, 0.4), with the target N(0, 1). Run i uses numpy's
default_rng([2026, 500 + i]). The dashed lines are the limits 1/(1 + chi^2): 1/(2/sqrt 3) = 0.866 for N(0, 2) and
e^(-2.25) = 0.105 for N(1.5, 1); for N(0, 0.4) the weight has an infinite second moment and the limit is 0."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

NMAX = 10 ** 6
NS = np.unique(np.round(10 ** np.linspace(1, 6, 600)).astype(np.int64))


def wide(z):
    x = math.sqrt(2) * z
    return math.sqrt(2) * np.exp(-x * x / 4)


def shift(z):
    x = z + 1.5
    return np.exp(-1.5 * x + 1.125)


def narrow(z):
    x = math.sqrt(0.4) * z
    return math.sqrt(0.4) * np.exp(0.75 * x * x)


PROPS = [(wide, "series1", r"\mathcal{N}(0, 2)", 2 / math.sqrt(3)),
         (shift, "series2", r"\mathcal{N}(1.5, 1)", math.exp(2.25)),
         (narrow, "series3", r"\mathcal{N}(0, 0.4)", math.inf)]


def ratios():
    out = []
    for i, (wf, _, _, _) in enumerate(PROPS):
        w = wf(np.random.default_rng([2026, 500 + i]).standard_normal(NMAX))
        s1 = np.cumsum(w)[NS - 1]
        s2 = np.cumsum(w * w)[NS - 1]
        out.append(s1 * s1 / (NS * s2))
    return out


R = ratios()
assert abs(1 / PROPS[0][3] - 0.866) < 0.0005 and abs(1 / PROPS[1][3] - 0.105) < 0.0005
assert abs(R[0][-1] - 1 / PROPS[0][3]) < 0.01 and abs(R[1][-1] - 1 / PROPS[1][3]) < 0.03
assert R[2][-1] < 0.6

ALT = ("A plot of the ratio of the effective sample size to n, from 0 to 1, against n from 10 to 10 to the 6 on a "
       "log scale. The curve for N(0, 2) settles at the dashed line 0.866, and the curve for N(1.5, 1) settles at "
       "the dashed line 0.105. The curve for N(0, 0.4) falls in steps.")


@figure("c13-imps-ess", size=(FULL, 3.0), aspect="auto", alt=ALT)
def draw(c):
    c.axes(1, 6, 0, 1, xlabel="n", ylabel=r"\mathrm{ESS}_n / n", xticks=range(1, 7),
           xticklabels=[f"10^{{{j}}}" for j in range(1, 7)], yticks=[0, 0.25, 0.5, 0.75, 1], origin=(1, 0),
           over=0.15)
    for r, (_, col, name, m) in zip(R, PROPS):
        if m < math.inf:
            c.segment((1, 1 / m), (6, 1 / m), color="muted", width=style.CTRL, dash="dashed")
        c.curve([(math.log10(n), v) for n, v in zip(NS, r)], color=col)
        c.label((6, r[-1]), name, pos="right", color=col, size="footnotesize")
