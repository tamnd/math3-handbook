"""A3, Chapter 7, fig:sdp-rubik-twists. The corner twists made by a quarter turn of the top face and of the front face.

The program models the cube by its 8 corner cubes at the points (+-1, +-1, +-1), each with three facelets whose normals
point along the axes. The twist of a corner cube is 0 when its facelet from the top or bottom face points up or down,
and 1 or 2 when that facelet sits one or two steps around the corner, counted counterclockwise seen from outside. A
clockwise quarter turn U of the top face leaves all twists 0. A clockwise quarter turn F of the front face gives the four
front corners the twists 1, 2, 1, 2, read from the top left clockwise; their sum is 6, divisible by 3.
"""

from itertools import product

from mhb.figlib import FULL, figure


def rot(v, axis, k):
    x, y, z = v
    for _ in range(k % 4):
        if axis == 0:
            x, y, z = x, -z, y
        elif axis == 1:
            x, y, z = z, y, -x
        else:
            x, y, z = -y, x, z
    return (x, y, z)


def turn(axis, sign):
    k = 3 if sign > 0 else 1                   # clockwise seen from outside the face

    def f(st):
        p, n = st
        return (rot(p, axis, k), rot(n, axis, k)) if p[axis] == sign else st
    return f


CORNERS = list(product((-1, 1), repeat=3))


def twists(move):
    tw = {}
    for p in CORNERS:
        q, n = move((p, (0, 0, p[2])))           # where the top or bottom facelet of corner p goes
        if n[2] != 0:
            tw[q] = 0
            continue
        axis = 0 if n[0] != 0 else 1
        ccw_next = 0 if q[0] * q[1] * q[2] > 0 else 1
        tw[q] = 1 if axis == ccw_next else 2
    return tw


TU = twists(turn(2, 1))
TF = twists(turn(1, -1))
assert set(TU.values()) == {0}
FRONT = {(-1, 1): TF[(-1, -1, 1)], (1, 1): TF[(1, -1, 1)], (1, -1): TF[(1, -1, -1)], (-1, -1): TF[(-1, -1, -1)]}
assert [FRONT[k] for k in ((-1, 1), (1, 1), (1, -1), (-1, -1))] == [1, 2, 1, 2]
assert sum(TF.values()) % 3 == 0

ALT = ("Two three by three faces of the cube. Left: the top face after a quarter turn U, with 0 written in each corner "
       "square and a curved arrow for the turn. Right: the front face after a quarter turn F, with the twists 1, 2, 1, 2 "
       "written in the corner squares from the top left going clockwise, and the note that the sum is 6.")


@figure("a3-sdp-rubik-twists", size=(FULL, 2.2), panels=2, alt=ALT)
def rubik(left, right):
    for c, vals, cap in ((left, {k: 0 for k in FRONT}, r"$U$: every twist is $0$"),
                         (right, FRONT, r"$F$: twists $1 + 2 + 1 + 2 = 6 \equiv 0$")):
        for i in range(3):
            for j in range(3):
                pts = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                corner = i != 1 and j != 1
                if corner:
                    c.region(pts, color="series1" if vals is FRONT else "muted", k=0.8, edge="ink", width=0.6)
                else:
                    c.polygon(pts, color="ink", width=0.6)
        for (x, y), t in vals.items():
            c.label((1.5 + 1.0 * x, 1.5 + 1.0 * y), str(t), pos="center", size="small")
        c.arc((1.5, 1.5), 0.45, 120, 420, color="series2", width=0.8, arrow="<-")
        c.caption = cap
