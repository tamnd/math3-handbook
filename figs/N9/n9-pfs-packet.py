"""N9, Chapter 11, fig:pfs-packet. A packet of the Klein-Gordon equation with mu = 4 and k0 = 3 at the times 0, 4 and 8.

The curves come from the integral over k by the trapezoidal rule. The program checks the envelope at t = 0, the group
velocity 3/5, the phase speed 5/3 of the marked crest, the maximum 0.984 of |u| at t = 8, and the error bound of
eq:pfs-packet.
"""

import cmath
import math

from mhb.figlib import FULL, figure

MU, K0 = 4.0, 3.0
TIMES = (0, 4, 8)


def omega(k):
    return math.sqrt(k * k + MU * MU)


def a(k):
    return math.sqrt(2 / math.pi) * math.exp(-2 * (k - K0) ** 2)


STEP = 0.02
KS = [K0 - 4 + STEP * i for i in range(401)]


def u(x, t):
    return STEP * sum(a(k) * cmath.exp(1j * (k * x - omega(k) * t)) for k in KS)


def envelope(x, t):
    return math.exp(-(x - 0.6 * t) ** 2 / 8)


W0, VG = omega(K0), K0 / omega(K0)
assert W0 == 5 and VG == 0.6
assert all(abs(u(x, 0) - cmath.exp(3j * x) * envelope(x, 0)) < 1e-12 for x in (-3, 0, 1.7))
PEAK = max(abs(u(4.8 + i / 50, 8)) for i in range(-50, 51))
assert f"{PEAK:.3f}" == "0.984"
START = -4 * math.pi / 3
CREST = [START + 5 / 3 * t for t in TIMES]
DOTS = [max((x + i / 200 for i in range(-80, 81)), key=lambda y: u(y, t).real) for t, x in zip(TIMES, CREST)]
assert all(abs(d - x) < 0.23 for d, x in zip(DOTS, CREST))
M = max((omega(k + 1e-3) - 2 * omega(k) + omega(k - 1e-3)) / 1e-6 for k in KS)
BOUND = M * 8 / 2 * STEP * sum(a(k) * (k - K0) ** 2 for k in KS)
GAP = max(abs(u(x / 10, 8) - cmath.exp(1j * (0.3 * x - 40)) * envelope(x / 10, 8)) for x in range(-20, 120))
assert GAP <= BOUND < 0.2501

ALT = ("Three rows over x from -8 to 13, for the times 0, 4 and 8 from top to bottom. Each row has a fast wave in a "
       "dashed bell-shaped envelope with the height 1. The middle of the envelope is at x = 0, 2.4 and 4.8. A dot on "
       "one crest is at the left foot of the envelope in the first row, at its middle in the second row and at its "
       "right foot in the third row.")


@figure("n9-pfs-packet", size=(FULL * 0.95, 2.9), aspect="auto", alt=ALT)
def draw(c):
    for row, t in enumerate(TIMES):
        y = -2.5 * row
        c.arrow((-8, y), (13.4, y), color="ink", width=0.5)
        for x in (-5, 0, 5, 10):
            c.tick((x, y), (0, 1))
        xs = [-7.5 + 20 * i / 700 for i in range(701)]
        for s in (1, -1):
            c.path([(x, y + s * envelope(x, t)) for x in xs[::4]], color="muted", width=0.7, dash="dashed")
        c.path([(x, y + u(x, t).real) for x in xs], color="series1", width=1.1)
        c.point((DOTS[row], y + u(DOTS[row], t).real), color="series2", r=2.0)
        c.label((-8, y), f"t = {t}", pos="left", size="footnotesize", gap=4)
    for x in (-5, 0, 5, 10):
        c.label((x, -6.15), str(x), pos="below", size="footnotesize")
    c.label((13.4, -5), "x", pos="right", size="footnotesize")
