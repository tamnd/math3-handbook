"""G16, Chapter 8, fig:cntc-liouville. A star-shaped curve in the plane and the flow of the field Z = z/2.

The program asserts that Z crosses the curve from the inside to the outside, that Z expands dq dp by the factor 1, and
that the area inside the curve psi_s(S) is e^s times the area inside S.
"""

import math

import numpy as np

from mhb.figlib import figure, style

w = np.linspace(0, 2 * math.pi, 241)
rho = 1 + 0.2 * np.cos(3 * w) + 0.12 * np.sin(2 * w)
S = np.stack([rho * np.cos(w), rho * np.sin(w)], axis=-1)
drho = -0.6 * np.sin(3 * w) + 0.24 * np.cos(2 * w)
tangent = np.stack([drho * np.cos(w) - rho * np.sin(w), drho * np.sin(w) + rho * np.cos(w)], axis=-1)
outer = np.stack([tangent[:, 1], -tangent[:, 0]], axis=-1)
assert np.all(np.sum(outer * S / 2, axis=1) > 0.2)
assert np.allclose(np.sum(outer * S, axis=1), rho**2)
area = lambda c: 0.5 * abs(np.sum(c[:-1, 0] * c[1:, 1] - c[1:, 0] * c[:-1, 1]))
FLOW = {s: math.exp(s / 2) * S for s in (-0.4, -0.2, 0.2, 0.4)}
for s, c in FLOW.items():
    assert math.isclose(area(c) / area(S), math.exp(s), rel_tol=1e-9)

ALT = ("Two panels with the same closed curve with three rounded bulges and a dot at the origin inside. On the left "
       "arrows start on the curve and point away from the origin, all to the outside. On the right two dashed curves of "
       "the same shape are inside the curve and two are outside.")


@figure("g16-cntc-liouville", size=(4.8, 2.4), panels=2, alt=ALT)
def draw(a, b):
    for c in (a, b):
        c.region(S, color="series1", k=0.88)
        c.point((0, 0), color="ink", r=1.5)
        c.view(-1.75, 1.95, -1.65, 1.65)
    for i in range(0, 240, 15):
        a.arrow(S[i], S[i] * 1.5, color="series2", width=0.8)
    a.path(S, color="series1", width=1.4)
    a.label((0, 0), "0", pos="below right")
    a.caption = r"the field $Z = \frac12z$"
    for s, c in FLOW.items():
        b.path(c, color="series2" if s > 0 else "series3", width=0.8, dash="dashed")
    b.path(S, color="series1", width=1.4)
    b.label((0, 0), "0", pos="below right")
    b.label(FLOW[0.4][0], "s = 0.4", pos="above", color="series2", halo=True)
    b.caption = "the flow of $Z$"
