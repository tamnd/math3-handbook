"""N4, Chapter 1, fig:foe-harvest. The logistic equation with harvesting, y' = y (1 - y) - h, for h = 0.16, 0.25, 0.3.

For h < 1/4 the equilibria are (1 +- sqrt(1 - 4h))/2, which is 0.2 and 0.8 for h = 0.16. For h = 1/4 they merge at
1/2, and for h > 1/4 there is none and each solution reaches 0 in finite time. The solutions start at
y(0) = 0.1, 0.35, 0.6, 0.9 and 1.2 and are computed by the classical Runge-Kutta method with the step 1/100,
until t = 12 or until y < 0. The program checks the equilibria, that for h = 0.16 the solutions above 0.2 end
near 0.8, and that for h = 0.3 every solution reaches 0 before t = 12.
"""

import math

from mhb.figlib import FULL, figure, style

RATES = (0.16, 0.25, 0.3)
STARTS = (0.1, 0.35, 0.6, 0.9, 1.2)
T1 = 12.0


def run(hr, y0, h=0.01):
    f = lambda y: y * (1 - y) - hr
    y, pts = y0, [(0.0, y0)]
    for k in range(int(round(T1 / h))):
        k1 = f(y)
        k2 = f(y + h / 2 * k1)
        k3 = f(y + h / 2 * k2)
        k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(((k + 1) * h, y))
        if y < 0:
            break
    return pts


def equilibria(hr):
    d = 1 - 4 * hr
    if d < -1e-12:
        return []
    r = math.sqrt(max(d, 0))
    return sorted({(1 - r) / 2, (1 + r) / 2})


assert [round(e, 12) for e in equilibria(0.16)] == [0.2, 0.8]
assert equilibria(0.25) == [0.5] and equilibria(0.3) == []
for y0 in STARTS[1:]:
    assert abs(run(0.16, y0)[-1][1] - 0.8) < 0.01
assert run(0.16, 0.1)[-1][1] < 0
assert all(run(0.3, y0)[-1][1] < 0 for y0 in STARTS)

ALT = ("Three panels of solution curves against t. With the harvest rate 0.16, the dashed lines y = 0.2 and "
       "y = 0.8 are equilibria: curves above 0.2 approach 0.8, and the curve from 0.1 falls to zero. With the "
       "rate 0.25 the two equilibria have merged at 0.5: curves above it fall slowly to it, curves below it fall "
       "to zero. With the rate 0.3 there is no equilibrium and every curve falls to zero.")
H_IN = 1.9


@figure("n4-foe-harvest", size=(FULL, H_IN), panels=3, aspect="auto", alt=ALT)
def harvest(*cs):
    for c, hr in zip(cs, RATES):
        c.view(-1.2, 14, -0.12, 1.4)
        c.axes(0, T1, 0, 1.25, xlabel="t", ylabel="y", xticks=[4, 8, 12], yticks=[0.5, 1])
        for e in equilibria(hr):
            c.segment((0, e), (T1, e), color="muted", width=style.CTRL, dash="dashed")
        for y0 in STARTS:
            c.curve([p for p in run(hr, y0) if p[1] >= 0], color="ink", width=style.VECTOR)
        c.caption = rf"$h = {hr}$"
