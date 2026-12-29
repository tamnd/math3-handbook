"""P6, Chapter 12, fig:fkac-forward. The Ornstein-Uhlenbeck density moves and widens.

The density of dX = -X dt + dB from 1, the normal law with the mean e^{-t} and the variance (1 - e^{-2t})/2, at
t = 0.1, 0.5, 1 and 3. The grey histogram, in bins of width 0.1, shows the values at t = 1 of OUSimulate
(examples/P6/feynmankac) with the seed 124: 10000 paths of the scheme of Euler and Maruyama with 1000 steps. The
program checks the mean 0.3778, its standard error 0.0066 and the variance 0.4308 of ex:fkac-ou-density.
"""

import math

import numpy as np
from mhb.figlib import WIDE, figure

from _fkac import bars, curve, gauss, legend, ou_simulate

TIMES = (0.1, 0.5, 1.0, 3.0)
DASH = ("solid", "dashed", "dotted", "dash dot")
X = ou_simulate(124, 1.0, 1.0, 1000, 10000)
EDGES = np.linspace(-2, 3, 51)
HEIGHTS = np.histogram(X, EDGES)[0] / (len(X) * 0.1)


def law(t):
    return math.exp(-t), (1 - math.exp(-2 * t)) / 2


assert abs(X.mean() - 0.3778) < 5e-5 and abs(math.sqrt(X.var() / len(X)) - 0.0066) < 5e-5
assert abs(X.var() - 0.4308) < 5e-5 and -2 < X.min() and X.max() < 3
assert max(float(gauss(law(t)[0], *law(t))) for t in TIMES) < 1.35 and HEIGHTS.max() < 0.7

ALT = ("Four bell curves over y from -2 to 3. The curve for t = 0.1 is tall and narrow, with its peak of about 1.3 "
       "near y = 0.9. The curves for t = 0.5, 1 and 3 have their peaks further left and lower, and the one for "
       "t = 3 is centred near 0 with the height of about 0.56. Behind them a grey histogram follows the curve for "
       "t = 1, with its peak near y = 0.37. A key at the top left names the four times.")


@figure("p6-fkac-forward", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def forward(c):
    c.axes(-2, 3, 0, 1.4, xlabel="y", ylabel="", xticks=[-1, 0, 1, 2, 3], yticks=[0.5, 1], over=0.15,
           zero="", origin=(-2, 0))
    bars(c, EDGES, [round(float(y), 4) for y in HEIGHTS], color="muted", k=0.7)
    for i, t in enumerate(TIMES):
        m, v = law(t)
        c.curve(curve(lambda y, m=m, v=v: gauss(y, m, v), -2, 3, 300), color=f"series{i + 1}", width=1.0,
                dash=DASH[i])
    legend(c, -1.8, 1.3, 0.16, 0.35,
           [(f"t = {t:g}", f"series{i + 1}", DASH[i]) for i, t in enumerate(TIMES)])
