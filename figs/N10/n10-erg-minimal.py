"""N10, Chapter 11, fig:erg-minimal. Minimal sets of a homeomorphism of the circle with a periodic orbit.

The map is f(x) = x + 1/3 + c sin(6 pi x) mod 1 with c = 0.03. Its lift F(x) = x + 1/3 + c sin(6 pi x) has
F' = 1 + 6 pi c cos(6 pi x) >= 1 - 6 pi c = 0.4345 > 0, so f is a homeomorphism, with the rotation number 1/3. The
orbits {0, 1/3, 2/3} and {1/6, 1/2, 5/6} have period 3, with the multipliers (1 + 6 pi c)^3 = 3.837 and
(1 - 6 pi c)^3 = 0.0820, so the first repels and the second attracts. The left panel draws F^3(x) - 1 against x
with the diagonal; it meets the diagonal exactly at the six points. The right panel draws the circle with the two
orbits and the orbit of x = 0.02, which runs to the attracting orbit. The program checks the multipliers, that
F^3(x) - 1 - x changes sign exactly six times around the circle, and that the orbit of 0.02 is within 10^-6 of the attracting orbit
after 30 steps.
"""

import math

from mhb.figlib import FULL, figure, style

C = 0.03


def F(x):
    return x + 1 / 3 + C * math.sin(6 * math.pi * x)


def F3(x):
    return F(F(F(x)))


assert 1 - 6 * math.pi * C > 0.4345 > 0
assert abs((1 + 6 * math.pi * C) ** 3 - 3.837) < 5e-4 and abs((1 - 6 * math.pi * C) ** 3 - 0.0820) < 5e-5
for x in (0, 1 / 3, 2 / 3, 1 / 6, 1 / 2, 5 / 6):
    assert abs(F3(x) - 1 - x) < 1e-12
G = [F3((k + 0.37) / 6000) - 1 - (k + 0.37) / 6000 for k in range(6000)]
assert sum(1 for k in range(6000) if G[k] * G[k - 1] < 0) == 6       # sign changes around the circle
ORB = [0.02]
for _ in range(40):
    ORB.append(F(ORB[-1]) % 1)
assert min(abs(ORB[30] - t) for t in (1 / 6, 1 / 2, 5 / 6)) < 1e-6


def at(t, r=1.0):
    return (r * math.cos(2 * math.pi * t), r * math.sin(2 * math.pi * t))


ALT = ("Two panels. Left: a wavy increasing curve on the unit square that crosses the dashed diagonal six times, "
       "steeply upward at 0, 1/3 and 2/3 (hollow dots) and gently at 1/6, 1/2 and 5/6 (solid dots). Right: a "
       "circle with a hollow triangle of three points and a solid triangle of three points, and an orbit of "
       "small dots spiralling from near a hollow point onto the solid triangle.")


@figure("n10-erg-minimal", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def minimal(a, b):
    a.view(-0.12, 1.12, -0.12, 1.12)
    a.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[1 / 3, 2 / 3, 1], xticklabels=["1/3", "2/3", "1"],
           yticks=[1 / 3, 2 / 3, 1], yticklabels=["1/3", "2/3", "1"], over=0.06)
    a.path([(0, 0), (1, 1)], color="muted", dash="dashed", width=style.CTRL)
    a.curve([(k / 600, F3(k / 600) - 1) for k in range(601)], color="ink", width=style.CURVE)
    for t in (0, 1 / 3, 2 / 3):
        a.point((t, t), r=1.8, hollow=True)
    for t in (1 / 6, 1 / 2, 5 / 6):
        a.point((t, t), r=1.8, color="accent")
    a.caption = "$F^3(x) - 1$"
    b.view(-1.3, 1.3, -1.3, 1.3)
    b.circle((0, 0), 1, color="muted", width=style.CONSTR)
    b.path([at(t) for t in (0, 1 / 3, 2 / 3)], closed=True, color="muted", dash="dashed", width=style.CTRL)
    b.path([at(t) for t in (1 / 6, 1 / 2, 5 / 6)], closed=True, color="accent", dash="dashed", width=style.CTRL)
    for k, t in enumerate(ORB[:12]):
        b.point(at(t, 1 - 0.012 * k), r=1.1)
    for t in (0, 1 / 3, 2 / 3):
        b.point(at(t), r=1.8, hollow=True)
    for t in (1 / 6, 1 / 2, 5 / 6):
        b.point(at(t), r=1.8, color="accent")
    b.caption = "the circle"
