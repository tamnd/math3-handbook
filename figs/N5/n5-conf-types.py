"""N5, Chapter 9, fig:conf-types.

(a) The elliptic map T with the fixed points 1 and -1 and the multiplier e^{i pi/6}, given by
(T(z) - 1)/(T(z) + 1) = e^{i pi/6} (z - 1)/(z + 1). The orbits of 0.4, 1.8 and -1.8 have period 12 and lie on the
circles |z - 1| = lambda |z + 1| with lambda = 3/7, 2/7, 7/2. (b) The hyperbolic map with the same fixed points and
the multiplier k = 2/3 at 1. The orbits of -0.95 +- 0.4i and -0.9 +- 1.2i move along circles through +-1 towards 1.

The method: the program iterates both maps, checks the period 12 and the Apollonius circles in (a), and checks in (b)
that each orbit stays on its circle through +-1 (centres +-0.078i and +-0.521i) and moves towards 1.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def mobius(mult):
    def T(z):
        w = mult * (z - 1) / (z + 1)
        return (1 + w) / (1 - w)
    return T


ELL = mobius(cmath.exp(1j * math.pi / 6))
HYP = mobius(2 / 3)
STARTS_A = {0.4: 3 / 7, 1.8: 2 / 7, -1.8: 7 / 2}
ORBITS_A = []
for z0, lam in STARTS_A.items():
    orbit = [complex(z0)]
    for _ in range(12):
        orbit.append(ELL(orbit[-1]))
    assert abs(orbit[12] - orbit[0]) < 1e-9
    assert all(abs(abs(z - 1) - lam * abs(z + 1)) < 1e-9 for z in orbit)
    ORBITS_A.append(orbit[:12])
APOLLONIUS = [((1 + l * l) / (1 - l * l), 2 * l / abs(1 - l * l)) for l in STARTS_A.values()]
assert [round(c, 3) for c, r in APOLLONIUS] == [1.45, 1.178, -1.178]
assert [round(r, 3) for c, r in APOLLONIUS] == [1.05, 0.622, 0.622]

STARTS_B = [-0.95 + 0.4j, -0.95 - 0.4j, -0.9 + 1.2j, -0.9 - 1.2j]
CENTRES_B = []
ORBITS_B = []
for z0 in STARTS_B:
    c = (abs(z0) ** 2 - 1) / (2 * z0.imag)
    CENTRES_B.append(c)
    orbit = [z0]
    for _ in range(8):
        orbit.append(HYP(orbit[-1]))
    assert all(abs(abs(z - 1j * c) ** 2 - 1 - c * c) < 1e-9 for z in orbit)
    assert all(abs(orbit[j + 1] - 1) < abs(orbit[j] - 1) for j in range(8))
    ORBITS_B.append(orbit)
assert [round(abs(c), 3) for c in CENTRES_B] == [0.078, 0.078, 0.521, 0.521]

ALT = ("Left: three circles, two around the point 1 and one around -1, each carrying twelve equally spaced orbit "
       "points of an elliptic map. Right: four circles through -1 and 1, each carrying orbit points that start near "
       "-1 and crowd together near 1.")


@figure("n5-conf-types", size=(FULL, 1.9), panels=2, share=False, aspect="equal", alt=ALT)
def types(a, b):
    a.view(-2.05, 2.75, -1.25, 1.3)
    for c, r in APOLLONIUS:
        a.circle((c, 0), r, color="muted", width=0.6)
    for orbit in ORBITS_A:
        for z in orbit:
            a.point((z.real, z.imag), color="accent")
    a.point((1, 0), label="1", pos="below", hollow=True)
    a.point((-1, 0), label="-1", pos="below", hollow=True)
    a.caption = "an elliptic map"
    b.view(-1.75, 1.75, -1.75, 1.8)
    for c in CENTRES_B:
        b.circle((0, c), math.sqrt(1 + c * c), color="muted", width=0.6)
    for orbit in ORBITS_B:
        for z in orbit:
            b.point((z.real, z.imag), color="accent")
    b.point((1, 0), hollow=True)
    b.label((1, 0), "1", pos="above left", halo=True)  # between the circles
    b.point((-1, 0), label="-1", pos="left", hollow=True)
    b.caption = "a hyperbolic map"
