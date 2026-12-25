"""P4, Chapter 11, fig:bpth-blumenthal. Three paths near the time 0, on a linear and on a logarithmic time axis.

The paths are sampled at the times 2^(-k/16), k = 0, ..., 960, with exact Gaussian increments. The program checks the
numbers of sign changes in the caption.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bpth import at_times, thin

T = 2.0 ** (-np.arange(960, -1, -1) / 16)
PATHS = {s: at_times(s, T) for s in (1, 2, 3)}
FLIPS = {s: np.flatnonzero((b[1:] > 0) != (b[:-1] > 0)) for s, b in PATHS.items()}
assert [len(FLIPS[s]) for s in (1, 2, 3)] == [46, 98, 46]
assert all(-0.6 < b.min() and b.max() < 0.9 for b in PATHS.values())
assert all(np.abs(b / np.sqrt(T)).max() < 3.6 for b in PATHS.values())
COLORS = {1: "series1", 2: "series2", 3: "series3"}

ALT = ("Two panels with the same three random paths. On the linear axis from 0 to 1 all of them start at 0, and their "
       "behaviour near 0 cannot be seen. On the logarithmic axis from 2 to the power -60 to 1 each quotient moves up and "
       "down around 0 over the whole width, between -3.6 and 3.6. Below the curves, three rows of marks "
       "show the sign changes. They come in groups, spread over the whole axis.")


@figure("p4-bpth-blumenthal", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def near_zero(a, b):
    a.axes(0, 1, -0.6, 0.9, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=[-0.5, 0, 0.5], over=0.1, origin=(0, -0.6), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.axes(-60, 0, -5.5, 2.6, xlabel=r"\log_2 t", ylabel=r"B_t/\sqrt{t}", xticks=[-60, -40, -20, 0],
           yticks=[-2, 0, 2], over=1.2, origin=(-60, -5.5), zero="")
    b.path([(-60, 0), (0, 0)], color="muted", width=0.3)
    for i, (s, p) in enumerate(PATHS.items()):
        a.curve(thin(np.concatenate([[0], T]), np.concatenate([[0], p])), color=COLORS[s], width=0.6)
        x = np.log2(T)
        b.curve(thin(x, p / np.sqrt(T), 480), color=COLORS[s], width=0.5)
        y = -4.0 - 0.5 * i
        for k in FLIPS[s]:
            m = round(float(x[k] + x[k + 1]) / 2, 3)
            b.segment((m, y - 0.18), (m, y + 0.18), color=COLORS[s], width=0.4)
