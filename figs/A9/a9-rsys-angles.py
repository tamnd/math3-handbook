"""A9, Chapter 7, fig:rsys-angles. The seven positions of two roots that are not proportional.

For each row of prop:rsys-pairs the program computes the angle and the ratio of the lengths from the two integers
a = <alpha, beta> and b = <beta, alpha>, draws the two vectors, and checks that they have these integers.
"""

import math

from mhb.figlib import FULL, figure


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def polar(r, degrees):
    return (r * math.cos(math.radians(degrees)), r * math.sin(math.radians(degrees)))


PAIRS = [(0, 0), (1, 1), (-1, -1), (1, 2), (-1, -2), (1, 3), (-1, -3)]
ROWS = []
for a, b in PAIRS:
    sign = 1 if a > 0 else -1
    theta = math.degrees(math.acos(sign * math.sqrt(a * b) / 2))
    ratio = math.sqrt(b / a) if a else 1.2
    alpha, beta = (1.0, 0.0), polar(ratio, theta)
    assert abs(2 * dot(alpha, beta) / dot(beta, beta) - a) < 1e-9
    assert abs(2 * dot(beta, alpha) / dot(alpha, alpha) - b) < 1e-9
    ROWS.append((a * b, round(theta), alpha, beta))
assert [t for _, t, _, _ in ROWS] == [90, 60, 120, 45, 135, 30, 150]
RATIO = {0: r"\text{any}", 1: "1", 2: r"\sqrt2", 3: r"\sqrt3"}

ALT = ("Seven pairs of arrows from a common point. In each pair alpha points to the right with length 1, and beta is "
       "the other arrow. The angles and the ratios of the length of beta to the length of alpha are: 90 degrees, any "
       "ratio; 60 degrees, 1; 120 degrees, 1; 45 degrees, square root of 2; 135 degrees, square root of 2; 30 "
       "degrees, square root of 3; 150 degrees, square root of 3.")


@figure("a9-rsys-angles", size=(FULL, 2.7), alt=ALT)
def angles(c):
    # two rows: four pairs above, three below
    places = [(0.3, 0.0), (2.9, 0.0), (5.9, 0.0), (8.3, 0.0), (1.5, -2.75), (4.3, -2.75), (8.2, -2.75)]
    c.view(-0.4, 9.9, -4.0, 1.5)
    for (p, t, alpha, beta), (x, y) in zip(ROWS, places):
        c.arrow((x, y), (x + alpha[0], y), color="accent", width=1.0)
        c.arrow((x, y), (x + beta[0], y + beta[1]), color="ink", width=1.0)
        c.angle((x, y), (x + 1, y), (x + beta[0], y + beta[1]), r=9 if t > 40 else 16, color="muted")
        c.point((x, y), r=1.2)
        c.label((x + 1, y), r"\alpha", pos=-60, color="accent")
        c.label((x + beta[0], y + beta[1]), r"\beta", pos=90 if t != 150 else 100)
        mid = x + (1 + min(0, beta[0])) / 2 if t != 30 else x + 0.75
        c.label((mid, y - 0.62), rf"{t}^\circ", pos="center")
        c.label((mid, y - 1.0), RATIO[p] if p else r"\text{any ratio}", pos="center")
