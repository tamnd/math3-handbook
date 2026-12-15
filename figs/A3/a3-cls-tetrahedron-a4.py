"""A3, Chapter 12, fig:cls-tetrahedron-a4. A_4 as the rotation group of a regular tetrahedron.

The tetrahedron has the vertices (1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1). Panel (a) shows an axis through a
vertex and the centre of the opposite face; the rotations by 120 and 240 degrees about it have order 3. Panel (b)
shows an axis through the midpoints of two opposite edges; the rotation by 180 degrees about it has order 2. The
program builds the rotation group from the two rotations as integer matrices, checks that it has 12 elements, that
each one permutes the four vertices by an even permutation, and that the element orders are 1, 2 (three times) and 3
(eight times).
"""

import math

from mhb.figlib import FULL, figure

V = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]


def apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) for i in range(3))


def mat_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
R3 = ((0, 0, 1), (1, 0, 0), (0, 1, 0))      # 120 degrees about (1, 1, 1)
R2 = ((1, 0, 0), (0, -1, 0), (0, 0, -1))    # 180 degrees about the x-axis
GROUP = [I3]
for m in GROUP:
    for g in (R3, R2):
        p = mat_mul(m, g)
        if p not in GROUP:
            GROUP.append(p)
assert len(GROUP) == 12


def perm(m):
    return [V.index(apply(m, v)) for v in V]


def sign(p):
    s = 1
    for i in range(4):
        for j in range(i + 1, 4):
            if p[i] > p[j]:
                s = -s
    return s


def order(m):
    k, p = 1, m
    while p != I3:
        k, p = k + 1, mat_mul(p, m)
    return k


assert all(sign(perm(m)) == 1 for m in GROUP)
assert sorted(order(m) for m in GROUP) == [1] + [2] * 3 + [3] * 8

A, B = math.radians(20), math.radians(15)
E3 = tuple(x / math.sqrt(3) for x in (1, 1, 1))
E1 = (1 / math.sqrt(2), -1 / math.sqrt(2), 0.0)
E2 = (E3[1] * E1[2] - E3[2] * E1[1], E3[2] * E1[0] - E3[0] * E1[2], E3[0] * E1[1] - E3[1] * E1[0])


def frame(v):
    """Coordinates in a frame whose third axis is the axis through (1, 1, 1), turned by A about that axis."""
    u, w, h = (sum(a * b for a, b in zip(v, e)) for e in (E1, E2, E3))
    return (u * math.cos(A) - w * math.sin(A), u * math.sin(A) + w * math.cos(A), h)


def P(v):
    x, y, z = frame(v)
    return (x, z * math.cos(B) - y * math.sin(B))


def depth(v):
    x, y, z = frame(v)
    return y * math.cos(B) + z * math.sin(B)


EDGES = [(i, j) for i in range(4) for j in range(i + 1, 4)]

ALT = ("Two drawings of the same regular tetrahedron. (a) A line through the top vertex and the centre of the face "
       "opposite it, with a curved arrow around it marked 120 degrees. (b) A line through the midpoints of two "
       "opposite edges, with a curved arrow around it marked 180 degrees.")


def solid(c):
    far = min(EDGES, key=lambda e: depth(V[e[0]]) + depth(V[e[1]]))
    for e in EDGES:
        c.segment(P(V[e[0]]), P(V[e[1]]), color="ink", width=0.7, dash="dashed" if e == far else "solid")
    for v in V:
        c.point(P(v), color="ink", r=1.4)


def spin(c, p, q, label, col):
    """The axis from p to q, drawn past both ends, with a turning arrow near q."""
    d = tuple(b - a for a, b in zip(p, q))
    c.segment(P(tuple(a - 0.35 * x for a, x in zip(p, d))), P(tuple(b + 0.3 * x for b, x in zip(q, d))),
              color=col, width=0.8, dash="dashed")
    end = P(tuple(b + 0.22 * x for b, x in zip(q, d)))
    pts = [(end[0] + 0.28 * math.cos(math.radians(t)), end[1] + 0.09 * math.sin(math.radians(t)))
           for t in range(200, 520, 10)]
    c.path(pts, color=col, width=0.7, arrow="->")
    c.label((end[0] + 0.3, end[1]), label, pos="right", size="footnotesize", color=col)


@figure("a3-cls-tetrahedron-a4", size=(FULL, 2.6), panels=2, alt=ALT)
def tetra(a, b):
    a.caption = r"order $3$: $4$ axes, $8$ rotations"
    solid(a)
    centre = tuple(sum(v[i] for v in V[1:]) / 3 for i in range(3))
    spin(a, centre, V[0], r"120^\circ", "series1")
    b.caption = r"order $2$: $3$ axes, $3$ rotations"
    solid(b)
    spin(b, (-1, 0, 0), (1, 0, 0), r"180^\circ", "series2")
