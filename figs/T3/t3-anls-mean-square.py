"""T3, Chapter 10, fig:anls-mean-square. The integral of |zeta(1/2 + it)|^2 from 0 to T with two main terms.

The program uses Simpson's rule with the step 0.02 and checks the values 295.6, 2276.4 and 5212.5 for T = 100, 500 and 1000,
and that the second main term is within 47 of the integral for T >= 50."""

import numpy as np

from _anpt import GAMMA
from _anzf import zeta
from mhb.figlib import FULL, figure

H, TOP = 0.02, 1000
t = np.linspace(0, TOP, round(TOP / H) + 1)
f = np.concatenate([np.abs(zeta(0.5 + 1j * part)) ** 2 for part in np.array_split(t, 100)])
area = np.concatenate([[0], np.cumsum((f[:-2:2] + 4 * f[1:-1:2] + f[2::2]) * (H / 3))])
T = t[::2]


def value(x):
    return float(np.interp(x, T, area))


assert all(abs(value(x) - v) < 0.1 for x, v in ((100, 295.6), (500, 2276.4), (1000, 5212.5)))
LOG = np.log(np.maximum(T, 1e-9))   # T log T has the limit 0 at T = 0
one = T * LOG
two = T * (LOG - np.log(2 * np.pi) + 2 * GAMMA - 1)
assert np.abs(two - area)[T >= 50].max() < 47 and abs(one[-1] - 6907.8) < 0.1
KEEP = slice(None, None, 125)
ALT = ("Two curves and a dotted line that rise from 0 as T goes to 1000. The dashed curve T log T is the highest and ends at 6908. The "
       "solid curve, the integral, ends at 5213, and the dotted curve stays very near it.")


@figure("t3-anls-mean-square", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def mean_square(c):
    c.axes(0, 1, 0, 7, xlabel="T", ylabel="", xticks=[0.25, 0.5, 0.75, 1], xticklabels=["250", "500", "750", "1000"],
           yticks=[2, 4, 6], yticklabels=["2000", "4000", "6000"], origin=(0, 0), over=0.04, zero="0")
    at = T[KEEP] / 1000
    c.curve(list(zip(at, one[KEEP] / 1000)), color="series2", dash="dashed", width=1.2)
    c.curve(list(zip(at, area[KEEP] / 1000)), color="series1", width=0.8)
    low = T[KEEP] >= 20
    c.curve(list(zip(at[low], two[KEEP][low] / 1000)), color="series3", dash="dotted", width=2.2)
    c.label((0.7, 0.7 * np.log(700)), r"T \log T", pos="above left", size="small", color="series2")
    c.label((0.75, value(750) / 1000), r"\int_0^T |\zeta(\frac12 + it)|^2 \, dt", pos="below right", size="small", color="series1")
