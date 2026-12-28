"""P6, Chapter 10, fig:hjb-riccati. The Riccati equation with the discount 1.

p' = p + p^2 - 1 with p(T) = 0 (a = -1/2, b = q = r = 1, g_T = 0), solved backward by the Runge-Kutta method with 400
steps per unit of time, as Riccati in examples/P6/control, on [0, T] for T = 1, 2, 4, 8. The program checks p(0) =
0.530330, 0.608320, 0.617923, 0.618034 and the limit (sqrt 5 - 1)/2.
"""

import math

from mhb.figlib import FULL, figure

from _hjb import riccati

GOLD = (math.sqrt(5) - 1) / 2
SOL = {T: riccati(-0.5, 1, 1, 1, 0, T, 400 * T) for T in (1, 2, 4, 8)}
for T, want in ((1, 0.530330), (2, 0.608320), (4, 0.617923), (8, 0.618034)):
    assert abs(SOL[T][1][0] - want) < 1e-6
assert abs(GOLD - 0.618034) < 1e-6 and all(p.max() <= GOLD + 1e-12 and p.min() >= 0 for _, p in SOL.values())

ALT = ("Four curves over the time from 0 to 8, with a thin horizontal line at the height 0.618. Each curve ends at 0 "
       "at its own right end, the times 1, 2, 4 and 8, and rises to the left. The solid curve on [0, 1] starts at "
       "about 0.53. The dashed curve on [0, 2] starts at about 0.61. The dash-dot curve on [0, 4] and the dotted "
       "curve on [0, 8] start on the line and stay on it until about 2 units of time before their ends.")


@figure("p6-hjb-riccati", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def riccati_curves(c):
    c.axes(0, 8, 0, 0.7, xlabel="t", ylabel="", xticks=[1, 2, 4, 8], yticks=[0.618], yticklabels=["0.618"],
           over=0.25, zero="0")
    c.path([(0, GOLD), (8, GOLD)], color="muted", width=0.4)
    for (T, (t, p)), dash, color in zip(SOL.items(), ("solid", "dashed", "dash dot", "dotted"),
                                       ("series1", "series2", "series3", "series4")):
        step = max(1, len(t) // 300)
        c.curve([(float(a), float(b)) for a, b in zip(t[::step], p[::step])] + [(float(T), 0.0)], color=color,
                width=0.9, dash=dash)
