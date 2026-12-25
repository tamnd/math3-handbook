"""A10, Chapter 7, fig:lieh-koszul. The Koszul resolution of k[x_1, x_2] over S @ S, and its tensor product with S.

The program multiplies the two matrices for some values of x and y, and checks that all entries are 0 for x = y.
"""

from itertools import product

from mhb.figlib import FULL, figure


def matrices(x, y):
    u = [x[0] - y[0], x[1] - y[1]]
    return [u[0], u[1]], [-u[1], u[0]]       # the row d_1 = (u_1, u_2) and the column d_2 = (-u_2, u_1)


for v in product(range(-2, 3), repeat=4):
    row, col = matrices(v[:2], v[2:])
    assert row[0] * col[0] + row[1] * col[1] == 0
    if v[:2] == v[2:]:
        assert row == col == [0, 0]

ALT = ("Two rows. The upper row is the Koszul resolution: S tensor S, two copies of S tensor S, S tensor S, and then "
       "S. The maps have the entries minus u2, u1 and u1, u2. Arrows go down to the lower row S, two copies of S, S, "
       "where both maps are 0. Below the lower row stand the general forms of degree 2, 1 and 0.")
DX, Y = 3.4, 1.7


@figure("a10-lieh-koszul", size=(FULL, 2.4), alt=ALT)
def koszul(c):
    top = (r"S \otimes S", r"(S \otimes S)^2", r"S \otimes S", "S")
    low = ("S", "S^2", "S")
    form = (r"g\,dx_1 \wedge dx_2", r"g_1\,dx_1 + g_2\,dx_2", "g")
    xs = (0, DX, 2 * DX, 3 * DX - 0.7)
    h = (0.58, 0.75, 0.58, 0.2)
    for x, t in zip(xs, top):
        c.label((x, Y), t, pos="center")
    maps = (r"\begin{pmatrix} -u_2 \\ u_1 \end{pmatrix}", r"\begin{pmatrix} u_1 & u_2 \end{pmatrix}", "")
    for i, t in enumerate(maps):
        p, q = (xs[i] + h[i] + 0.05, Y), (xs[i + 1] - h[i + 1] - 0.05, Y)
        c.arrow(p, q, width=0.8)
        if t:
            c.label(((p[0] + q[0]) / 2, Y), t, pos="above", size="small")
    for i in range(3):
        c.arrow((xs[i], Y - 0.35), (xs[i], 0.35), color="muted", width=0.7)
        c.label((xs[i], 0), low[i], pos="center")
        c.label((xs[i], -0.65), form[i], pos="center", size="small", color="accent")
        if i < 2:
            c.arrow((xs[i] + 0.35, 0), (xs[i + 1] - 0.35, 0), width=0.8)
            c.label(((xs[i] + xs[i + 1]) / 2, 0), "0", pos="above", size="small")
