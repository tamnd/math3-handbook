"""N9, Chapter 10, fig:pcs-viscous. The traveling wave (1 - tanh(x/(4e)))/2 at t = 0 for e = 0.2, 0.1 and 0.03.

The program asserts that the wave solves w' = -w(1 - w)/(2e), and that it needs the length 4e log 9 = 8.8e from 0.9 to 0.1.
"""

from math import log, tanh

from mhb.figlib import FULL, figure


def w(x, e):
    return 0.5 * (1 - tanh(x / (4 * e)))


EPS = (0.2, 0.1, 0.03)
for e in EPS:
    for x in (-0.3, 0.0, 0.17):
        d = (w(x + 1e-6, e) - w(x - 1e-6, e)) / 2e-6
        assert abs(d + w(x, e) * (1 - w(x, e)) / (2 * e)) < 1e-6
    half = 2 * e * log(9)
    assert abs(w(-half, e) - 0.9) < 1e-12 and abs(w(half, e) - 0.1) < 1e-12
assert abs(4 * log(9) - 8.8) < 0.02
COL = {0.2: "muted", 0.1: "series2", 0.03: "series1"}

ALT = ("Three smooth curves that fall from 1 at the left to 0 at the right and pass through 1/2 at x = 0. The curve for the "
       "largest viscosity falls slowly, the one for the smallest is nearly a jump. A thin line shows the jump at x = 0.")


@figure("n9-pcs-viscous", size=(FULL * 0.8, 1.9), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-1.5, 1.5, 0, 1.15, xlabel="x", ylabel="u", xticks=[-1, 1], yticks=[1], over=0.08, halo=("y1",))
    c.path([(-1.5, 1), (0, 1), (0, 0), (1.5, 0)], color="ink", width=0.5)
    for e in EPS:
        c.path([(-1.5 + 3 * k / 400, w(-1.5 + 3 * k / 400, e)) for k in range(401)], color=COL[e], width=1.3)
    for i, e in enumerate(EPS):
        c.segment((0.72, 0.98 - 0.13 * i), (0.88, 0.98 - 0.13 * i), color=COL[e], width=1.3)
        c.label((0.88, 0.98 - 0.13 * i), f"\\varepsilon = {e}", pos="right", size="footnotesize", gap=3)
