"""A6, Chapter 5, fig:tnsm-cc. The two idempotents of C ⊗_R C, seen through ψ(z ⊗ w) = (zw, z w̄).

An element of C ⊗_R C is stored by its four real coordinates in the basis 1 ⊗ 1, 1 ⊗ i, i ⊗ 1, i ⊗ i, and multiplied
by (z ⊗ w)(z' ⊗ w') = zz' ⊗ ww', with Gaussian integers scaled by 2 so that all numbers stay integers. The program
checks that e1 = (1 ⊗ 1 - i ⊗ i)/2 and e2 = (1 ⊗ 1 + i ⊗ i)/2 satisfy e1^2 = e1, e2^2 = e2, e1 e2 = 0 and
e1 + e2 = 1 ⊗ 1, that ψ is multiplicative on the basis, that ψ(e1) = (1, 0) and ψ(e2) = (0, 1), and that the four
images of the basis have determinant -4 as real vectors, so ψ is one to one.
"""

from itertools import product

from mhb.figlib import FULL, figure

BASIS = [(0, 0), (0, 1), (1, 0), (1, 1)]  # (a, b) is i^a ⊗ i^b


def ipow(n):
    return [(1, 0), (0, 1), (-1, 0), (0, -1)][n % 4]


def cmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def tmul(x, y):
    """Product in C ⊗ C of elements given as {(a, b): coefficient}, a, b in {0, 1}; i^2 = -1 in each factor."""
    out = {}
    for (a, b), s in x.items():
        for (c, d), t in y.items():
            sign = (-1 if a + c == 2 else 1) * (-1 if b + d == 2 else 1)
            key = ((a + c) % 2, (b + d) % 2)
            out[key] = out.get(key, 0) + sign * s * t
    return {k: v for k, v in out.items() if v}


def psi(x):
    """ψ(i^a ⊗ i^b) = (i^(a + b), i^a (-i)^b), extended linearly."""
    z1, z2 = (0, 0), (0, 0)
    for (a, b), s in x.items():
        p, q = ipow(a + b), cmul(ipow(a), ipow(-b))
        z1, z2 = (z1[0] + s * p[0], z1[1] + s * p[1]), (z2[0] + s * q[0], z2[1] + s * q[1])
    return z1, z2


E1, E2, ONE = {(0, 0): 1, (1, 1): -1}, {(0, 0): 1, (1, 1): 1}, {(0, 0): 1}  # 2 e1, 2 e2, 1 ⊗ 1
assert tmul(E1, E1) == {k: 2 * v for k, v in E1.items()} and tmul(E2, E2) == {k: 2 * v for k, v in E2.items()}
assert tmul(E1, E2) == {} and {k: E1.get(k, 0) + E2.get(k, 0) for k in BASIS if E1.get(k, 0) + E2.get(k, 0)} == {(0, 0): 2}
for u, v in product(BASIS, BASIS):
    pu, pv, puv = psi({u: 1}), psi({v: 1}), psi(tmul({u: 1}, {v: 1}))
    assert puv == (cmul(pu[0], pv[0]), cmul(pu[1], pv[1]))
assert psi(E1) == ((2, 0), (0, 0)) and psi(E2) == ((0, 0), (2, 0))
ROWS = [[*psi({u: 1})[0], *psi({u: 1})[1]] for u in BASIS]


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


assert det(ROWS) == -4

ALT = ("Two panels, each a complex plane with the unit circle. The left panel shows the first coordinate zw of "
       "ψ(z ⊗ w), the right panel the second coordinate z times the conjugate of w. Left: 1 ⊗ 1 and e1 at 1, i ⊗ i at "
       "-1, i ⊗ 1 and 1 ⊗ i at i, e2 at 0. Right: 1 ⊗ 1, i ⊗ i and e2 at 1, i ⊗ 1 at i, 1 ⊗ i at -i, e1 at 0. The "
       "idempotent e1 is drawn in one colour and e2 in another.")


def plane(c):
    c.circle((0, 0), 1, color="light", width=0.5)
    c.segment((-1.5, 0), (1.5, 0), color="muted", width=0.4)
    c.segment((0, -1.5), (0, 1.5), color="muted", width=0.4)
    c.view(-1.8, 2.4, -2.0, 1.6)


@figure("a6-tnsm-cc", size=(FULL, 2.6), panels=2, alt=ALT)
def cc(a, b):
    plane(a)
    a.point((1, 0), r=2.2, color="series1")
    a.label((1, 0), r"1 \otimes 1,\ e_1", pos="below right", size="scriptsize")
    a.point((-1, 0), r=2.0)
    a.label((-1, 0), r"i \otimes i", pos="below left", size="scriptsize")
    a.point((0, 1), r=2.0)
    a.label((0, 1), r"i \otimes 1,\ 1 \otimes i", pos="above right", size="scriptsize")
    a.point((0, 0), r=2.2, color="series2")
    a.label((0, 0), "e_2", pos="below left", size="scriptsize", color="series2")
    a.label((0, -1.75), "zw", pos="center", size="scriptsize", gap=0)
    plane(b)
    b.point((1, 0), r=2.2, color="series2")
    b.label((1, 0), r"1 \otimes 1,\ i \otimes i,\ e_2", pos="below right", size="scriptsize")
    b.point((0, 1), r=2.0)
    b.label((0, 1), r"i \otimes 1", pos="above right", size="scriptsize")
    b.point((0, -1), r=2.0)
    b.label((0, -1), r"1 \otimes i", pos="below right", size="scriptsize")
    b.point((0, 0), r=2.2, color="series1")
    b.label((0, 0), "e_1", pos="below left", size="scriptsize", color="series1")
    b.label((0, -1.75), r"z\bar w", pos="center", size="scriptsize", gap=0)
