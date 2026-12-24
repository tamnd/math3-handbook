"""N4, Chapter 4, fig:dep-error-growth. The distance of two Lorenz solutions on a logarithmic scale.

The two solutions of fig:dep-opening, from xi and xi + 10^-8 e_1, by rk4 with h = 0.001 on [0, 30]. The figure
draws log10 of their distance d(t) in R^3. A line fitted to log d on the part where d < 10^-2 has the slope
0.88 (natural logarithm), so the distance grows like e^{0.88 t} on average; the dashed line has this slope. After
the time where d reaches the size of the attractor, d stops growing and moves between about 1 and 50.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style
from n4kit import lorenz, lorenz_start, rk4

XI = lorenz_start()
TS, XS = rk4(lorenz, [*XI, XI[0] + 1e-8, XI[1], XI[2]], 0.0, 30.0, 30000)
D = np.linalg.norm(XS[:, 0:3] - XS[:, 3:6], axis=1)
D[0] = 1e-8
SEL = (TS > 1) & (D < 1e-2)
SLOPE, ICPT = np.polyfit(TS[SEL], np.log(D[SEL]), 1)
assert abs(SLOPE - 0.88) < 0.01, SLOPE
assert 1 < np.max(D) < 60 and np.max(D[TS < 5]) < 1e-5 and np.min(D[TS > 20]) > 0.5
LD = np.log10(D)

ALT = ("A jagged curve that rises from minus 8 at the time 0 to about 1.6 at the time 22, close to a dashed straight "
       "line, on a vertical scale of powers of 10. After the time 22 the curve stays between about 0.6 and 1.7 and "
       "does not rise further.")
H_IN = 2.3


@figure("n4-dep-error-growth", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def error_growth(c):
    c.view(-2.5, 32.2, -10.2, 3.4)
    yt = [-8, -6, -4, -2, 0, 2]
    c.axes(0, 30, -9, 2.4, xlabel="t", ylabel="d", xticks=[10, 20], yticks=yt,
           yticklabels=[rf"10^{{{t}}}" for t in yt], origin=(0, -9), zero="")
    t1 = 23.0
    c.segment((0, ICPT / math.log(10)), (t1, (ICPT + SLOPE * t1) / math.log(10)), color="accent",
              width=style.CTRL, dash="dashed")
    c.path([(float(t), float(v)) for t, v in zip(TS[::5], LD[::5])], color="ink", width=style.VECTOR)
    c.label((14, (ICPT + SLOPE * 14) / math.log(10) - 1.6), r"\sim e^{0.88\,t}", pos="right", color="accent",
            size="footnotesize")
