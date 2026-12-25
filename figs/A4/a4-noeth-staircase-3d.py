"""A4, Chapter 11, fig:noeth-staircase-3d. The standard monomials of (x^3, y^2, z^2, xyz) in F[x, y, z] as cubes.

The monomial x^a y^b z^c is the unit cube with its corner at (a, b, c). The program lists the standard monomials in
the box [0, 3) x [0, 2) x [0, 2) with the function of examples/A4/monomial, checks that there are 10 and that xyz and
x^2 y z are missing, and draws the faces of the stack that the eye can see: a face toward +x, +y or +z, with no cube
behind it in that direction.
"""

from _noeth import member, minimal, standard

from mhb.figlib import figure

GENS = [(3, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 1)]
assert minimal(GENS) == sorted(GENS)
CUBES = set(standard(GENS, (3, 2, 2)))
assert len(CUBES) == 10 and (1, 1, 1) not in CUBES and (2, 1, 1) not in CUBES
assert all(member(GENS, (a, b, c)) for a in range(4) for b in range(3) for c in range(3) if (a, b, c) not in CUBES)

ALT = ("Ten unit cubes stacked into the corner of the axes x, y and z: three along x, two along y and two along z, "
       "with the cubes at (1, 1, 1) and (2, 1, 1) missing, so the stack has a notch at the top, in front on the "
       "right. The cubes are the standard monomials of (x^3, y^2, z^2, xyz).")

E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
SHADE = {0: 0.80, 1: 0.68, 2: 0.55}


def face(cube, k):
    """The four corners of the face of the cube on the side +e_k."""
    a = list(cube)
    a[k] += 1
    i, j = [m for m in range(3) if m != k]
    out = []
    for di, dj in ((0, 0), (1, 0), (1, 1), (0, 1)):
        p = list(a)
        p[i] += di
        p[j] += dj
        out.append(tuple(p))
    return out


@figure("a4-noeth-staircase-3d", size=(3.0, 2.6), view=(30, 24), alt=ALT)
def stack(c):
    c.axes3(length=(4.0, 2.9, 2.9), labels=("x", "y", "z"))
    for cube in sorted(CUBES):
        for k in range(3):
            nb = tuple(cube[m] + E[k][m] for m in range(3))
            if nb not in CUBES:
                c.polygon3(face(cube, k), fill="accent", k=SHADE[k], opacity=1.0, edge="ink", width=0.5)
