"""N2, Chapter 15, fig:sg-gauss-law.

A plane section through a solid W. The boundary curve is rho(theta) = 1 + 0.18 cos(3 theta) + 0.08 sin(2 theta) in
polar coordinates. The charge q_1 sits at (0.15, 0.1) inside, the charge q_2 at (2.0, 0.3) outside. Twelve field
lines leave each charge, as rays at the angles k pi/6 (for q_2 turned by pi/12), with an arrow at the end. The rays
of q_1 have the length 1.65; the rays of q_2 have the length 3.4 if they meet W and 1.3 if they do not. The dashed
circle of radius 0.3 around q_1 is the section of the small sphere of the proof.

The method: plain drawing in the plane. The program counts the crossings of each ray with the boundary curve, by the
sign changes of the function |x| - rho(angle of x) along the ray: each ray of q_1 crosses once, and each ray of q_2
crosses 0 or 2 times. It checks that the small circle lies inside W and that q_2 lies outside.
"""

import math

import numpy as np

from mhb.figlib import figure

Q1, Q2 = np.array([0.15, 0.1]), np.array([2.0, 0.3])
LEN, EPS = 1.65, 0.3


def rho(t):
    return 1 + 0.18 * math.cos(3 * t) + 0.08 * math.sin(2 * t)


def level(p):
    return math.hypot(p[0], p[1]) - rho(math.atan2(p[1], p[0]))


def crossings(q, a, length=LEN):
    d = np.array([math.cos(a), math.sin(a)])
    vals = [level(q + s * d) for s in np.linspace(0, length, 2001)]
    return sum(1 for u, v in zip(vals, vals[1:]) if u * v < 0)


ANGLES1 = [k * math.pi / 6 for k in range(12)]
ANGLES2 = [k * math.pi / 6 + math.pi / 12 for k in range(12)]
assert all(crossings(Q1, a) == 1 for a in ANGLES1)
LEN2 = {a: 3.4 if crossings(Q2, a, 3.4) else 1.3 for a in ANGLES2}
assert all(crossings(Q2, a, LEN2[a]) in (0, 2) for a in ANGLES2) and sum(LEN2[a] > 2 for a in ANGLES2) >= 2
assert level(Q2) > 0
assert all(level(Q1 + EPS * np.array([math.cos(a), math.sin(a)])) < 0 for a in np.linspace(0, 2 * math.pi, 73))
ALT = ("A closed blob-shaped curve with a charge q1 inside and a charge q2 outside to the right. Straight field "
       "lines with arrows leave each charge in all directions. Every line from q1 crosses the curve once, going "
       "out. Some lines from q2 cross the curve twice, going in and coming out again. A small dashed circle "
       "surrounds q1.")


@figure("n2-gauss-law", size=(3.8, 2.6), alt=ALT)
def gauss_law(c):
    t = np.linspace(0, 2 * math.pi, 241)
    curve = [(rho(a) * math.cos(a), rho(a) * math.sin(a)) for a in t]
    c.region(curve, color="accent", k=0.88)
    c.path(curve, color="ink", width=1.1, closed=True)
    for q, angles, color in ((Q1, ANGLES1, "accent"), (Q2, ANGLES2, "muted")):
        for a in angles:
            d = np.array([math.cos(a), math.sin(a)])
            length = LEN if q is Q1 else LEN2[a]
            c.path([q + 0.12 * d, q + length * d], color=color, width=0.7, arrow="->")
    c.circle(Q1, EPS, color="ink", width=0.6, dash="dashed")
    c.point(Q1, color="accent")
    c.label(Q1 + 0.47 * np.array([math.cos(1.83), math.sin(1.83)]), "q_1", pos="center", color="accent")
    c.point(Q2)
    c.label(Q2 + np.array([0.55, 0.0]), "q_2", pos="center")
    c.label((rho(1.83) * math.cos(1.83), rho(1.83) * math.sin(1.83)), r"\partial W", pos=105)
    c.label((0.62, -0.37), "W", pos="center")
