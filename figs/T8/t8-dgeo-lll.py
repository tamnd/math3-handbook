"""T8, Chapter 1, fig:dgeo-lll. The three bases of the plane lattice in the example of the LLL algorithm.

The program runs the algorithm on (11, 2), (15, 4) with fractions, and checks the basis after two passes, the last
basis, the two exchanges and the area 14 of each parallelogram.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]


def run(p, q):
    states, swaps = [(p, q)], 0
    while True:
        m = F(dot(p, q), dot(p, p))
        t = round(m)
        q = (q[0] - t * p[0], q[1] - t * p[1])
        m -= t
        if dot(q, q) - m * m * dot(p, p) >= (F(3, 4) - m * m) * dot(p, p):
            return states + [(p, q)], swaps
        p, q, swaps = q, p, swaps + 1
        states.append((p, q))


STATES, SWAPS = run((11, 2), (15, 4))
assert SWAPS == 2 and STATES == [((11, 2), (15, 4)), ((4, 2), (11, 2)), ((3, -2), (4, 2)), ((3, -2), (1, 4))]
SHOW = [STATES[0], STATES[2], STATES[3]]
assert all(abs(p[0] * q[1] - p[1] * q[0]) == 14 for p, q in SHOW)
LAT = [(3 * a + b, -2 * a + 4 * b) for a in range(-20, 21) for b in range(-20, 21)]
BOX = [(-2, 27.5), (-2, 8), (-2, 5.5)]

ALT = ("Three panels with the same lattice at the same scale, and in each of them two arrows from 0 and their "
       "parallelogram. Left: two long arrows to (11, 2) and (15, 4) and a very thin parallelogram. Middle: the arrows "
       "(3, -2) and (4, 2). Right: the arrows (3, -2) and (1, 4), almost at a right angle.")


@figure("t8-dgeo-lll", size=(FULL, 1.75), panels=3, ratios=(29.5, 10, 7.5), alt=ALT)
def plot(*cs):
    for c, (p, q), (x0, x1), pos in zip(cs, SHOW, BOX, (("below", "above"), ("below", "above"), ("below", "above"))):
        c.view(x0, x1, -4.5, 7)
        c.region([(0, 0), p, (p[0] + q[0], p[1] + q[1]), q], color="accent", edge="accent", width=0.6)
        for v in [v for v in LAT if x0 <= v[0] <= x1 and -4.5 <= v[1] <= 7]:
            c.point(v, color="ink", r=1.1)
        for v, s, w in ((p, "b_1", pos[0]), (q, "b_2", pos[1])):
            c.arrow((0, 0), v, color="ink", width=0.9)
            c.label(v, s, pos=w, size="footnotesize", gap=3)
