"""C13, Chapter 8, fig:drmc-opening. The binned distance d_n of Section 8.1 after n steps of random walk Metropolis
with the uniform step on [-1, 1] from x_0 = 3, for the standard normal target and the Cauchy target: 10^4 chains,
20 bins of mass 1/20 under the target. The plotted values are those of the table in Section 8.1, from the Go program
in examples/C13/drift with the seeds (2026, 81) and (2026, 82). Checked: a rerun here with numpy's generator and the
seed 81 gives values within 0.03 of the table at every n; the normal values at n = 10, 20, 30 fall by a factor between
1.6 and 2 every 5 steps on average; the Cauchy value at n = 400 is above 0.025, more than the floor 0.0173."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

NS = [0, 10, 20, 30, 40, 50, 100, 200, 400]
NORMAL = [0.950, 0.447, 0.145, 0.046, 0.021, 0.015, 0.018, 0.017, 0.018]
CAUCHY = [0.950, 0.531, 0.312, 0.207, 0.150, 0.119, 0.065, 0.046, 0.032]
FLOOR = 0.0173
NC, NB, X0 = 10000, 20, 3.0
ERF = np.frompyfunc(math.erf, 1, 1)


def normal_cdf(x):
    return 0.5 * (1 + ERF(x / math.sqrt(2)).astype(float))


def cauchy_cdf(x):
    return 0.5 + np.arctan(x) / math.pi


def binned(logpi, cdf, rng):
    x = np.full(NC, X0)
    out = {}
    for n in range(NS[-1] + 1):
        if n in NS:
            j = np.minimum((cdf(x) * NB).astype(int), NB - 1)
            p = np.bincount(j, minlength=NB) / NC
            out[n] = 0.5 * np.abs(p - 1 / NB).sum()
        y = x + rng.uniform(-1, 1, NC)
        acc = np.log(rng.random(NC)) < logpi(y) - logpi(x)
        x = np.where(acc, y, x)
    return [out[n] for n in NS]


RNG = np.random.default_rng(81)
RN = binned(lambda t: -t * t / 2, normal_cdf, RNG)
RC = binned(lambda t: -np.log1p(t * t), cauchy_cdf, RNG)
assert max(abs(a - b) for a, b in zip(RN, NORMAL)) < 0.03, RN
assert max(abs(a - b) for a, b in zip(RC, CAUCHY)) < 0.03, RC
assert 1.6 ** 4 < NORMAL[1] / NORMAL[3] < 2.0 ** 4
assert CAUCHY[-1] > 0.025 > FLOOR

ALT = ("The distance to the target, on a logarithmic scale from 0.01 to 1, against the number of steps from 0 to 400. "
       "Both series start at 0.95. Circles for the normal target fall steeply along a straight line to about 0.02 by "
       "40 steps and then stay on the dashed floor line at 0.0173. Squares for the Cauchy target fall slowly: 0.31 at "
       "20 steps, 0.065 at 100 steps and 0.032 at 400 steps, still above the floor.")


def square(x, y, d=0.022, e=0.027):
    return [(x - d, y - e), (x + d, y - e), (x + d, y + e), (x - d, y + e)]


@figure("c13-drmc-opening", size=(FULL, 2.4), aspect="auto", alt=ALT)
def draw(cv):
    cv.axes(0, 4, -2, 0, xlabel="n", ylabel=r"\hat d_n", xticks=[0, 0.5, 1, 2, 3, 4],
            xticklabels=["0", "50", "100", "200", "300", "400"], yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"],
            origin=(0, -2), over=0.15, zero="")
    lf = math.log10(FLOOR)
    cv.segment((0, lf), (4, lf), color="muted", width=style.CTRL, dash="dashed")
    pn = [(n / 100, math.log10(v)) for n, v in zip(NS, NORMAL)]
    pc = [(n / 100, math.log10(v)) for n, v in zip(NS, CAUCHY)]
    cv.curve(pn, color="series1", width=style.CTRL)
    cv.curve(pc, color="series2", width=style.CTRL, dash="dashed")
    for p in pn:
        cv.point(p, r=1.5, color="series1", hollow=True)
    for p in pc:
        cv.polygon(square(*p), fill="series2", color="series2", width=0.3)
