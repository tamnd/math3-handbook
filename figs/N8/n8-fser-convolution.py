"""N8, Chapter 1, fig:fser-convolution. A step function smoothed by convolution with a narrow hat.

The step f is 1 on (-pi/2, pi/2) and 0 on the rest of (-pi, pi]. The hat is h(theta) = (2 pi/delta)(1 - |theta|/delta)
for |theta| < delta and 0 elsewhere, with delta = 0.5; its peak is 2 pi/delta = 12.57 and its mean (1/2 pi) int h is 1.
The convolution (f * h)(theta) = (1/2 pi) int f(theta - phi) h(phi) d phi is continuous: it is 1 on [-pi/2 + delta,
pi/2 - delta], 0 on [pi/2 + delta, 3 pi/2 - delta], and on the ramp [pi/2 - delta, pi/2 + delta] it is the tail of the
hat, 1 - (1 + u/delta)^2/2 for u = theta - pi/2 in [-delta, 0] and (1 - u/delta)^2/2 for u in [0, delta]. So it is 1/2
at pi/2 and 1/8 at pi/2 + delta/2. The program checks the closed form against the midpoint rule with 4000 points.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
DELTA = 0.5


def f(t):
    return 1.0 if abs(t) < PI / 2 else 0.0


def hat(t):
    return 2 * PI / DELTA * max(0.0, 1 - abs(t) / DELTA)


def ramp(u):
    if u <= -DELTA:
        return 1.0
    if u >= DELTA:
        return 0.0
    return 1 - (1 + u / DELTA) ** 2 / 2 if u <= 0 else (1 - u / DELTA) ** 2 / 2


def conv(t):
    return ramp(abs(t) - PI / 2)


def conv_num(t, m=4000):
    s = 0.0
    for i in range(m):
        p = -DELTA + (i + 0.5) * 2 * DELTA / m
        s += f(t - p) * hat(p)
    return s * 2 * DELTA / m / (2 * PI)


assert abs(2 * PI / DELTA - 12.57) < 0.005
assert abs(sum(hat(-DELTA + (i + 0.5) * 2 * DELTA / 4000) for i in range(4000)) * 2 * DELTA / 4000 / (2 * PI) - 1) < 1e-6
for t in (0.0, 0.9, PI / 2 - 0.3, PI / 2, PI / 2 + 0.1, PI / 2 + 0.25, 2.5, -1.4):
    assert abs(conv(t) - conv_num(t)) < 2e-4
assert conv(PI / 2) == 0.5 and abs(conv(PI / 2 + DELTA / 2) - 0.125) < 1e-12

ALT = ("Two panels. Left: the hat h, a narrow triangle of height about 12.6 over the interval from -0.5 to 0.5. "
       "Right: on the interval from -pi to pi, the step function that is 1 between -pi/2 and pi/2 and 0 outside, "
       "and its convolution with the hat: the same plateau, with the two jumps replaced by smooth ramps of width 1 "
       "that pass through 1/2 at plus and minus pi/2.")


@figure("n8-fser-convolution", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", ratios=(1, 2), alt=ALT)
def convolution(left, right):
    left.axes(-1.1, 1.1, 0, 13.5, xlabel=r"\theta", ylabel="", xticks=[-DELTA, DELTA],
              xticklabels=[r"-\delta", r"\delta"], yticks=[2 * PI / DELTA], yticklabels=[r"\tfrac{2\pi}{\delta}"],
              over=0.25, zero="")
    left.polyline([(-1.0, 0), (-DELTA, 0), (0, 2 * PI / DELTA), (DELTA, 0), (1.0, 0)], color="series2", width=1.0)
    left.label((0.25, PI / DELTA), "h", pos="right", size="scriptsize", color="series2", gap=3)
    left.caption = r"the hat $h$, $\delta = 0.5$"
    right.axes(-PI - 0.1, PI + 0.4, 0, 1.35, xlabel=r"\theta", ylabel="", xticks=[-PI, -PI / 2, PI / 2, PI],
               xticklabels=[r"-\pi", r"-\tfrac{\pi}{2}", r"\tfrac{\pi}{2}", r"\pi"], yticks=[0.5, 1], over=0.3,
               zero="", origin=(-PI - 0.1, 0))
    right.path([(-PI, 0), (-PI / 2, 0)], color="ink", width=1.0)
    right.path([(-PI / 2, 1), (PI / 2, 1)], color="ink", width=1.0)
    right.path([(PI / 2, 0), (PI, 0)], color="ink", width=1.0)
    right.function(conv, -PI, PI, n=800, color="series1", width=1.0, dash="dashed")
    right.label((-0.6, 1), "f", pos="above", size="scriptsize", color="ink", gap=2)
    right.label((PI / 2 + 0.3, conv(PI / 2 + 0.3)), "f * h", pos="right", size="scriptsize", color="series1", gap=3)
    right.caption = r"the step $f$ and $f * h$"
