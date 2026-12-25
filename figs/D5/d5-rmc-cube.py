"""D5, Chapter 9, fig:rmc-cube. The seven monomials of degree at most 2 in three variables as subcubes.

The filled points of a cube are the points where the monomial has the value 1. The program checks their number.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

SETS = [(), (1,), (2,), (3,), (1, 2), (1, 3), (2, 3)]
POINTS = list(product((0, 1), repeat=3))
ONES = {S: [p for p in POINTS if all(p[i - 1] for i in S)] for S in SETS}
assert all(len(ONES[S]) == 2 ** (3 - len(S)) for S in SETS)

ALT = ("Seven cubes with the axes x1 to the right, x2 to the back and x3 upwards. For the monomial 1 all eight points "
       "are filled. For x1, x2 and x3 the four points of the right, the back and the top face are filled. For x1x2, "
       "x1x3 and x2x3 the two points of one edge are filled.")


def at(p, ox, oy):
    return (ox + p[0] + 0.45 * p[1], oy + p[2] + 0.35 * p[1])


@figure("d5-rmc-cube", size=(FULL * 0.95, 2.7), alt=ALT)
def draw(c):
    place = {(): (0, 0), (1,): (2.6, 0), (2,): (5.0, 0), (3,): (7.4, 0),
             (1, 2): (2.6, -2.7), (1, 3): (5.0, -2.7), (2, 3): (7.4, -2.7)}
    for S, (ox, oy) in place.items():
        ones = ONES[S]
        if len(S) == 1:
            i = S[0] - 1
            j, k = [t for t in range(3) if t != i]
            face = []
            for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)):
                p = [0, 0, 0]
                p[i], p[j], p[k] = 1, u, v
                face.append(at(p, ox, oy))
            c.polygon(face, fill=tint("accent", 0.75), color="accent", width=0.5)
        for p in POINTS:
            for t in range(3):
                if p[t] == 0:
                    q = p[:t] + (1,) + p[t + 1:]
                    on = p in ones and q in ones
                    c.segment(at(p, ox, oy), at(q, ox, oy), color="accent" if on else "muted", width=1.1 if on else 0.5)
        for p in POINTS:
            on = p in ones
            c.point(at(p, ox, oy), color="accent" if on else "muted", r=2.2 if on else 1.6, hollow=not on)
        name = " ".join(f"x_{i}" for i in S) or "1"
        c.label((ox + 0.7, oy - 0.42), name, pos="center", size="small", gap=0)
    ox, oy = -0.1, -2.5
    for p, name, pos in (((0.8, 0, 0), "x_1", "right"), ((0, 1.3, 0), "x_2", "right"), ((0, 0, 0.8), "x_3", "above")):
        c.arrow((ox, oy), at(p, ox, oy), color="ink", width=0.6)
        c.label(at(p, ox, oy), name, pos=pos, size="scriptsize", gap=1.5)
