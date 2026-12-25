"""P4, Chapter 5, fig:ppp-shot-noise. A simulated path of shot noise, numpy seed 6.

The arrivals form a Poisson process of rate 5 on [-20, 12], and each one adds exp(-(t - x)) to the current at the
time t >= x. The figure shows [0, 12], with the arrivals as ticks, the mean 5 and the band of one standard deviation
sqrt(2.5). The program checks the current at the end of the window against the sum over the arrivals.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(6)
END = 12.0
X = np.sort(-20 + (END + 20) * rng.random(rng.poisson(5 * (END + 20)))).tolist()


def current(t):
    return sum(math.exp(x - t) for x in X if x <= t)


SEEN = [x for x in X if x > 0]
PATH, last, level = [], 0.0, current(0.0)
for x in SEEN + [END]:
    PATH += [(last + s, level * math.exp(-s)) for s in np.linspace(0, x - last, 9).tolist()]
    level, last = level * math.exp(last - x) + 1, x
assert abs(PATH[-1][1] - current(END)) < 1e-9
TOP = max(y for _, y in PATH)
assert TOP < 11.5
SD = math.sqrt(2.5)

ALT = (f"A jagged path from 0 to 12 that jumps up by 1 at each of the {len(SEEN)} arrivals and falls smoothly between "
       "them. It moves around the dashed mean 5. A shaded band shows one standard deviation, 1.58, on each "
       "side of the mean. The arrivals are ticks below the path.")


@figure("p4-ppp-shot-noise", size=(FULL, 2.2), aspect="auto", alt=ALT)
def shot_noise(c):
    c.axes(0, 12.4, -1, TOP + 0.6, xlabel="t", ylabel="I(t)", xticks=[0, 4, 8, 12], yticks=[0, 5, 10] if TOP > 9.5
           else [0, 5], over=0.1, origin=(0, -1), zero="")
    c.region([(0, 5 - SD), (END, 5 - SD), (END, 5 + SD), (0, 5 + SD)], color="muted", k=0.8)
    c.segment((0, 5), (END, 5), color="series2", width=0.7, dash="dashed")
    c.curve(PATH, color="series1", width=0.8)
    for x in SEEN:
        c.segment((x, -0.7), (x, -0.15), color="ink", width=0.4)
