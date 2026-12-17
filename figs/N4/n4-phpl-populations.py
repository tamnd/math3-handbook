"""N4, Chapter 11, fig:phpl-populations. The two populations of x' = x(2 - y), y' = y(x - 1) against time.

The solution with x(0) = y(0) = 2 by rk4 with h = 0.001 over two periods. The period is the time of the first return
to the half-line y = 2, x > 1 going up, which the program checks to be 4.615 to three places; it also checks the
averages 1 and 2 over one period, and that the maxima of y come later than the maxima of x by less than half a
period.
"""

import numpy as np
from phplkit import solve

from mhb.figlib import WIDE, figure, style


def lv(p):
    return np.array([p[0] * (2 - p[1]), p[1] * (p[0] - 1)])


H_STEP = 0.001
PTS = solve(lv, (2.0, 2.0), 10.0, 10000)
TS = np.arange(len(PTS)) * H_STEP
up = [k for k in range(20, len(PTS)) if PTS[k - 1, 1] < 2 <= PTS[k, 1] and PTS[k, 0] > 1]
k1 = up[0]
fr = (2 - PTS[k1 - 1, 1]) / (PTS[k1, 1] - PTS[k1 - 1, 1])
PERIOD = (k1 - 1 + fr) * H_STEP
assert abs(PERIOD - 4.615) < 5e-4, PERIOD
assert abs(PTS[:k1, 0].mean() - 1) < 2e-3 and abs(PTS[:k1, 1].mean() - 2) < 2e-3
END = int(round(2 * PERIOD / H_STEP))
PTS, TS = PTS[:END + 1], TS[:END + 1]
kx = [k for k in range(1, END) if PTS[k - 1, 0] < PTS[k, 0] >= PTS[k + 1, 0]]
ky = [k for k in range(1, END) if PTS[k - 1, 1] < PTS[k, 1] >= PTS[k + 1, 1]]
assert ky and all(0 < TS[b] - TS[a] < PERIOD / 2 for a, b in zip(kx, ky) if b > a)
YMAX = float(PTS[:, 1].max())

ALT = ("A graph of two curves against time over two periods. The accent prey curve and the dark predator curve "
       "rise and fall periodically; each predator peak comes shortly after a prey peak. Dashed horizontal lines "
       "mark the averages 1 and 2.")


@figure("n4-phpl-populations", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def populations(c):
    c.view(-0.3, 10.0, -0.25, YMAX + 0.5)
    c.axes(0, 9.6, 0, YMAX + 0.3, xlabel="t", ylabel="", xticks=[2, 4, 6, 8], yticks=[1, 2, 3], zero="0")
    for v in (1, 2):
        c.segment((0, v), (9.4, v), color="muted", width=style.CONSTR, dash="dashed")
    c.path([(float(t), float(x)) for t, x in zip(TS[::10], PTS[::10, 0])], color="accent", width=style.CURVE)
    c.path([(float(t), float(y)) for t, y in zip(TS[::10], PTS[::10, 1])], color="ink", width=style.CURVE)
    kmin = int(np.argmin(PTS[:k1, 0]))
    c.label((TS[kmin], PTS[kmin, 0]), "x", pos="below", color="accent", size="footnotesize", halo=True, gap=4)
    c.label((TS[ky[0]], PTS[ky[0], 1]), "y", pos="above", size="footnotesize", halo=True, gap=4)
