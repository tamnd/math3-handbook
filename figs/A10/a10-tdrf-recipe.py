"""A10, Chapter 13, fig:tdrf-recipe. How to compute a derived functor on the right.

The program checks the independence of the choice for F = Hom(Z/2, -) and the group Z/4. The two injective resolutions
Q/Z -> Q/Z by 4, and the same one with a contractible part Q/Z -> Q/Z by 1, give values with the same cohomology.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure


def orders(multipliers):
    """The orders of H^0 and H^1 of Hom(Z/2, -) for a sum of complexes Q/Z -> Q/Z by m."""
    kernel = cokernel = 1
    for m in multipliers:
        zero = m % 2 == 0                                             # the map m on the two elements of order 1, 2
        kernel, cokernel = kernel * (2 if zero else 1), cokernel * (2 if zero else 1)
    return kernel, cokernel


assert orders([4]) == orders([4, 1]) == (2, 2)

ALT = ("On the left the object A with two arrows s and s' to the objects L and L' in a shaded region with the name of "
       "the adapted class. Arrows from L and from L' go to a third object N in the region. An arrow F leads to the "
       "right side, where F(L) and F(L') have arrows with the sign of an isomorphism to F(N), and all three are in a "
       "frame with the name RF(A).")


def oval(x, y, a, b, n=80):
    return [(x + a * cos(2 * pi * i / n), y + b * sin(2 * pi * i / n)) for i in range(n)]


def link(c, p, q, s, t, **kw):
    n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    u = (q[0] - p[0]) / n, (q[1] - p[1]) / n
    a, b = (p[0] + s * u[0], p[1] + s * u[1]), (q[0] - t * u[0], q[1] - t * u[1])
    c.arrow(a, b, width=1.0, color=kw.get("color", "ink"))
    if "name" in kw:
        c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), kw["name"], pos=kw["side"], gap=3, size="small",
                color=kw.get("color", "ink"))


@figure("a10-tdrf-recipe", size=(0.95 * FULL, 1.75), alt=ALT)
def recipe(c):
    c.region(oval(3.35, 0, 1.75, 1.5), color="accent", k=0.88, edge="accent", width=0.7)
    c.label((4.75, 1.05), r"\mathcal{L}", pos="above right", color="accent")
    a, l1, l2, n = (0, 0), (2.7, 0.85), (2.7, -0.85), (4.4, 0)
    for p, name in ((a, "A"), (l1, "L"), (l2, "L'"), (n, "N")):
        c.label(p, name, pos="center")
    link(c, a, l1, 0.3, 0.3, name="s", side="above left")
    link(c, a, l2, 0.3, 0.3, name="s'", side="below left")
    link(c, l1, n, 0.3, 0.3)
    link(c, l2, n, 0.3, 0.3)
    c.arrow((5.5, 0), (6.9, 0), label="F", at=0.5, pos="above", width=1.0)
    c.rounded_rect(7.3, -1.4, 11.3, 1.4, 0.35, color="muted", width=0.7)
    c.label((11.3, 1.1), r"\mathbf{R}F(A)", pos="right", color="accent")
    f1, f2, fn = (8.1, 0.85), (8.1, -0.85), (10.4, 0)
    for p, name in ((f1, "F(L)"), (f2, "F(L')"), (fn, "F(N)")):
        c.label(p, name, pos="center")
    link(c, f1, fn, 0.6, 0.6, name=r"\cong", side="above right", color="accent")
    link(c, f2, fn, 0.6, 0.6, name=r"\cong", side="below right", color="accent")
