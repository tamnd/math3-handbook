"""N2, Chapter 13, fig:green-annulus.

The annulus 1 <= |x| <= 2 cut into four quarters by dashed segments on the axes. The outer circle runs
counterclockwise and the inner circle runs clockwise. Next to each dashed segment, two small arrows show the
boundaries of the two quarters that meet there, running in opposite directions.

The method: the program writes the counterclockwise boundary of each quarter as a polygon, checks that each has
positive signed area close to 3 pi / 4, and checks that on each cut the two quarters run in opposite directions.
"""

import math

import numpy as np

from mhb.figlib import figure

R1, R2 = 1.0, 2.0


def quarter(k, n=200):
    a = np.linspace(k * math.pi / 2, (k + 1) * math.pi / 2, n)
    outer = [(R2 * math.cos(t), R2 * math.sin(t)) for t in a]
    inner = [(R1 * math.cos(t), R1 * math.sin(t)) for t in a[::-1]]
    return outer + inner


def signed(poly):
    m = len(poly)
    return sum(poly[i][0] * poly[(i + 1) % m][1] - poly[(i + 1) % m][0] * poly[i][1] for i in range(m)) / 2


for k in range(4):
    assert abs(signed(quarter(k)) - 3 * math.pi / 4) < 1e-3
    q, nxt = quarter(k), quarter((k + 1) % 4)
    inward = np.subtract(q[len(q) // 2], q[len(q) // 2 - 1])
    outward = np.subtract(nxt[0], nxt[-1])
    assert np.allclose(inward, -outward)
S = np.linspace(0, 2 * math.pi, 145)
RING = ([(R2 * math.cos(t), R2 * math.sin(t)) for t in S] + [(R1 * math.cos(t), R1 * math.sin(t)) for t in S[::-1]])
ALT = ("A shaded ring between a circle of radius 1 and a circle of radius 2, centred at the origin. Arrows on the "
       "outer circle run counterclockwise and arrows on the inner circle run clockwise. Four dashed segments on the "
       "positive and negative axes cut the ring into four quarters. Beside each dashed segment, two small arrows "
       "point in opposite directions along it.")


@figure("n2-green-annulus", size=(2.6, 2.6), alt=ALT)
def annulus(c):
    c.region(RING, color="accent", k=0.88)
    c.circle((0, 0), R2, color="accent", width=1.2)
    c.circle((0, 0), R1, color="accent", width=1.2)
    for deg in (45, 135, 225, 315):
        t = math.radians(deg)
        c.arrow((R2 * math.cos(t - 0.04), R2 * math.sin(t - 0.04)), (R2 * math.cos(t + 0.04), R2 * math.sin(t + 0.04)),
                color="accent", width=1.2)
        c.arrow((R1 * math.cos(t + 0.06), R1 * math.sin(t + 0.06)), (R1 * math.cos(t - 0.06), R1 * math.sin(t - 0.06)),
                color="accent", width=1.2)
    for k in range(4):
        t = k * math.pi / 2
        e = np.array([math.cos(t), math.sin(t)])
        nrm = np.array([-math.sin(t), math.cos(t)])
        c.segment(R1 * e, R2 * e, color="ink", width=0.7, dash="dashed")
        c.arrow(1.7 * e - 0.1 * nrm, 1.3 * e - 0.1 * nrm, color="ink", width=0.8)
        c.arrow(1.3 * e + 0.1 * nrm, 1.7 * e + 0.1 * nrm, color="ink", width=0.8)
    c.point((0, 0), "0", pos="below left")
