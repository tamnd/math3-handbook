"""N4, Chapter 8, fig:strm-comparison. The solutions sin t of y'' + y = 0 and sin 2t of y'' + 4y = 0 on [0, 2 pi]
(thm:strm-comparison).

The program checks both equations by second differences and that between two zeros of sin t there is a zero of
sin 2t, and in fact of each solution sin(2t - phi).
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

TS = np.linspace(0.0, 2 * math.pi, 801)
for t in TS[3:-3:41]:
    e = 1e-4
    for q, f in ((1.0, lambda s: math.sin(s)), (4.0, lambda s: math.sin(2 * s))):
        d2 = (f(t + e) - 2 * f(t) + f(t - e)) / e ** 2
        assert abs(d2 + q * f(t)) < 1e-4
for phi in np.linspace(0.0, math.pi, 13):
    for a in (0.0, math.pi):
        s = np.linspace(a, a + math.pi, 2001)
        v = np.sin(2 * s - phi)
        assert np.any(v[1:] * v[:-1] <= 0)
Z1 = [0.0, math.pi, 2 * math.pi]
Z2 = [k * math.pi / 2 for k in range(5)]

ALT = ("Two curves on the interval from 0 to 2 pi. The curve sin t has the zeros 0, pi and 2 pi. The curve sin 2t "
       "oscillates twice as fast, with the zeros 0, pi over 2, pi, 3 pi over 2 and 2 pi, so it has a zero between "
       "each two zeros of sin t.")
H_IN = 1.9


@figure("n4-strm-comparison", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def comparison(c):
    c.view(-0.5, 6.9, -1.4, 1.45)
    c.axes(0, 6.7, -1.25, 1.3, xlabel="t", ylabel="y", xticks=[math.pi, 2 * math.pi], xticklabels=[r"\pi", r"2\pi"],
           yticks=[-1, 1], over=0.3, halo=True)
    c.path([(float(t), math.sin(t)) for t in TS], color="series1", width=style.CURVE)
    c.path([(float(t), math.sin(2 * t)) for t in TS], color="series2", width=style.VECTOR, dash="dashed")
    for z in Z1:
        c.point((z, 0.0), color="series1")
    for z in Z2[1::2]:
        c.point((z, 0.0), color="series2")
    c.label((math.pi / 2, 1.0), r"\sin t", pos="above", color="series1", size="footnotesize")
    c.label((5 * math.pi / 4, -1.0), r"\sin 2t", pos="below", color="series2", size="footnotesize")
