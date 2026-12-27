"""P6, Chapter 6, fig:wsol-marginals. The laws at several times of the Ornstein-Uhlenbeck process from 1.

The equation dX = -X dt + dB from x = 1. The law of X_t is normal with the mean e^{-t} and the variance
(1 - e^{-2t})/2; its density p(t, x, y) solves the backward equation in (t, x), as in ex:wsol-ou-backward. The
figure shows the densities in y for t = 0.1, 0.3, 1 and 3 and the stationary density with the variance 1/2 (dashed).
"""

import math

from mhb.figlib import FULL, figure

from _wsol import curve


def density(t):
    """The density of X_t."""
    m, v = math.exp(-t), (1 - math.exp(-2 * t)) / 2
    return lambda y: math.exp(-(y - m) ** 2 / (2 * v)) / math.sqrt(2 * math.pi * v)


TIMES = (0.1, 0.3, 1, 3)
PEAKS = [density(t)(math.exp(-t)) for t in TIMES]
assert 1.3 < PEAKS[0] < 1.35 and all(p > q for p, q in zip(PEAKS, PEAKS[1:]))
assert abs(density(3)(0) - 1 / math.sqrt(math.pi)) < 0.01

ALT = ("Four bell curves and a dashed one on the interval from -2 to 2. The tallest and narrowest curve, with a peak "
       "of about 1.3, sits near 0.9. The next ones are lower and wider and their peaks move to the left, toward 0. "
       "The last solid curve, at time 3, lies almost on the dashed curve centred at 0 with a peak of about 0.56.")


@figure("p6-wsol-marginals", size=(FULL, 2.2), aspect="auto", alt=ALT)
def marginals(c):
    c.axes(-2, 2, 0, 1.4, xlabel="y", ylabel="", xticks=[-1, 0, 1, 2], yticks=[0.5, 1], over=0.1, origin=(-2, 0),
           zero="")
    c.curve(curve(lambda y: math.exp(-y * y) / math.sqrt(math.pi), -2, 2), color="muted", width=0.6, dash="dashed")
    for t, color in zip(TIMES, ("series1", "series2", "series3", "series4")):
        c.curve(curve(density(t), -2, 2, 300), color=color, width=0.7)
        m = math.exp(-t)
        c.label((m, density(t)(m)), f"t = {t:g}", pos="above left" if t == 3 else "above right",
                size="scriptsize")
