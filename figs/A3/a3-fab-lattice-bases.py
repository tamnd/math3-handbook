"""A3, Chapter 8, fig:fab-lattice-bases. Two bases of Z^2 and a basis of a smaller lattice.

Left: the standard basis e1 = (1, 0), e2 = (0, 1) and its unit square. Middle: the basis u = (2, 1), v = (3, 2) of the same
lattice Z^2, since the matrix with rows u and v has determinant 1; its parallelogram has area 1 and holds no lattice point
except a corner. Right: the vectors (2, 1) and (1, 3), with determinant 5; their parallelogram has area 5, and the
points inside it are not integer combinations of the two vectors. The program checks the determinants and counts the
points of Z^2 in each half-open parallelogram.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

PAIRS = [((1, 0), (0, 1)), ((2, 1), (3, 2)), ((2, 1), (1, 3))]
DETS = [u[0] * v[1] - u[1] * v[0] for u, v in PAIRS]
assert DETS == [1, 1, 5]


def inside(u, v):
    d = u[0] * v[1] - u[1] * v[0]
    out = []
    for x in range(-2, 8):
        for y in range(-2, 8):
            s = Fr(x * v[1] - y * v[0], d)
            t = Fr(u[0] * y - u[1] * x, d)
            if 0 <= s < 1 and 0 <= t < 1:
                out.append((x, y))
    return out


assert [len(inside(u, v)) for u, v in PAIRS] == [abs(d) for d in DETS]

ALT = ("Three panels of integer points. Left: the arrows (1, 0) and (0, 1) and the shaded unit square. Middle: the "
       "arrows (2, 1) and (3, 2) and their shaded parallelogram of area 1, which holds no other integer point. Right: "
       "the arrows (2, 1) and (1, 3) and their shaded parallelogram of area 5, which holds four integer points besides "
       "the origin.")

CAPS = [r"$e_1, e_2$: a basis, $\det = 1$", r"$(2,1), (3,2)$: a basis, $\det = 1$",
        r"$(2,1), (1,3)$: $\det = 5$, not a basis"]


@figure("a3-fab-lattice-bases", size=(FULL, 1.9), panels=3, alt=ALT)
def bases(*cs):
    for c, (u, v), cap in zip(cs, PAIRS, CAPS):
        w = (u[0] + v[0], u[1] + v[1])
        c.region([(0, 0), u, w, v], color="series1", k=0.85, edge="series1", width=0.6)
        for x in range(0, 6):
            for y in range(0, 5):
                c.point((x, y), r=1.1, color="muted")
        for p in inside(u, v):
            if p != (0, 0):
                c.point(p, r=1.8, color="series2")
        c.arrow((0, 0), u, color="ink", width=1.0)
        c.arrow((0, 0), v, color="ink", width=1.0)
        c.point((0, 0), r=1.8)
        c.caption = cap
