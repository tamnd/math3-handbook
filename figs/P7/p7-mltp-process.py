"""P7, Chapter 9, fig:mltp-process. One simulated study with 100 tests on one side: 80 true hypotheses and 20 effects of 3
standard errors. (a) The numbers R(t) and V(t) of all p-values up to t and of those with a true hypothesis. (b) The
estimated rate 100 t/R(t), the true share V(t)/R(t), and the cut of the rule with q = 0.1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M, TRUE, Q, END = 100, 80, 0.1, 0.05
rng = np.random.default_rng(2)
x = rng.standard_normal(M) + np.where(np.arange(M) < TRUE, 0.0, 3.0)
p = np.array([0.5 * math.erfc(v / math.sqrt(2)) for v in x])
order = np.sort(p)
R = max(k for k in range(1, M + 1) if order[k - 1] <= Q * k / M)
T = Q * R / M
WRONG = int((p[:TRUE] <= T).sum())
assert (R, WRONG) == (22, 2) and abs(T - 0.022) < 1e-12


def steps(values):
    pts, n = [(0.0, 0)], 0
    for v in sorted(values):
        if v > END:
            break
        pts += [(v, n), (v, n + 1)]
        n += 1
    return pts + [(END, n)]


def ratio(count, top):
    """The points of count(t)/R(t) on [first p-value, END], with the jumps."""
    grid = [t for t in order if t <= END] + [END]
    pts = []
    for a, b in zip(grid, grid[1:]):
        for t in np.linspace(a, b, 5, endpoint=False):
            pts.append((float(t), count(float(t))))
        pts.append((float(b) - 1e-9, count(float(b) - 1e-9)))
    return [(t, min(v, top)) for t, v in pts]


def every(t):
    return int((p <= t).sum())


def wrong(t):
    return int((p[:TRUE] <= t).sum())


EST = ratio(lambda t: M * t / every(t), 1.0)
FDP = ratio(lambda t: wrong(t) / every(t), 1.0)
assert (every(END), wrong(END)) == (25, 5)

ALT = ("(a) Two rising step curves on the interval from 0 to 0.05. The upper one, R, reaches 22 at the dashed line t = 0.022 and ends at 25. "
       "The lower one, V, has the height 2 there and ends at 5. (b) A saw-toothed rising curve, the estimated rate, which crosses the dashed "
       "height 0.1 at t = 0.022, and a step curve, the true share, which has the height 0.09 there. Both end at 0.2.")


@figure("p7-mltp-process", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def process(a, b):
    top = int(every(END)) + 2
    a.axes(0, END, 0, top, xlabel="t", ylabel="", xticks=[0.01, 0.02, 0.03, 0.04, 0.05], yticks=[5, 10, 15, 20, 25], over=0.0, zero="0")
    a.curve(steps(p))
    a.curve(steps(p[:TRUE]), color="ink", width=0.9)
    a.helper((T, 0), (T, R))
    a.label((0.041, every(0.041) - 1), "R(t)", pos="below", color="accent", size="footnotesize")
    a.label((0.041, wrong(0.041) + 1), "V(t)", pos="above", size="footnotesize")
    a.caption = "two counting processes"
    b.axes(0, END, 0, 0.3, xlabel="t", ylabel="", xticks=[0.01, 0.02, 0.03, 0.04, 0.05], yticks=[0.1, 0.2, 0.3], over=0.0, zero="0")
    b.curve(EST)
    b.curve(FDP, color="ink", width=0.9)
    b.segment((0, Q), (END, Q), color="muted", width=0.7, dash="dashed")
    b.helper((T, 0), (T, Q))
    b.caption = "estimated rate and true share"
