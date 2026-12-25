"""A10, Chapter 13, fig:tdrf-composite. The hypothesis on the derived functor of a composite.

The program computes Hom(Z/2, -) and Ext^1(Z/2, -) of cyclic groups: Z/2 is not acyclic for this functor.
"""

from math import cos, gcd, pi, sin

from mhb.figlib import FULL, figure


def hom_ext(n):
    """The orders of Hom(Z/2, Z/n) and Ext^1(Z/2, Z/n), the kernel and the cokernel of 2 on Z/n."""
    image = {2 * x % n for x in range(n)}
    return sum(2 * x % n == 0 for x in range(n)), n // len(image)


assert hom_ext(2) == (2, 2) and hom_ext(3) == (1, 1) and all(hom_ext(n) == (gcd(2, n),) * 2 for n in range(1, 20))

ALT = ("Three columns. On the left the object A has an arrow to L in a shaded region with the name script L, and the "
       "group Q/Z is in the lower part of the region. In the middle a shaded region script M has the objects F(L) and "
       "J. Arrows F go from L to F(L), and from Q/Z to the group Z/2, which is below the region. A dashed arrow goes "
       "from Z/2 to J. On the right are GF(L), G(J) and, in gray, G(Z/2), at the ends of arrows G.")


def oval(x, y, a, b, n=80):
    return [(x + a * cos(2 * pi * i / n), y + b * sin(2 * pi * i / n)) for i in range(n)]


@figure("a10-tdrf-composite", size=(0.95 * FULL, 2.0), alt=ALT)
def composite(c):
    c.region(oval(2.5, 0, 1.0, 1.85), color="accent", k=0.88, edge="accent", width=0.7)
    c.region(oval(6.7, 0.75, 1.45, 1.1), color="accent", k=0.88, edge="accent", width=0.7)
    c.label((1.7, 1.45), r"\mathcal{L}", pos="above left", color="accent")
    c.label((7.75, 1.6), r"\mathcal{M}", pos="above right", color="accent")
    top, low, out = 1.15, 0.3, -1.25
    for p, name in (((0, top), "A"), ((2.5, top), "L"), ((2.5, out), r"\mathbb{Q}/\mathbb{Z}"),
                    ((6.4, top), "F(L)"), ((7.25, low), "J"), ((6.0, out), r"\mathbb{Z}/2"),
                    ((10.6, top), "GF(L)"), ((10.6, low), "G(J)")):
        c.label(p, name, pos="center")
    c.label((10.6, out), r"G(\mathbb{Z}/2)", pos="center", color="muted")
    c.arrow((0.3, top), (2.2, top), width=1.0)
    c.arrow((2.8, top), (5.8, top), width=1.0)
    c.label((4.2, top), "F", pos="above")
    c.arrow((7.0, top), (9.9, top), width=1.0)
    c.label((8.9, top), "G", pos="above")
    c.arrow((3.1, out), (5.5, out), width=1.0)
    c.label((4.2, out), "F", pos="above")
    c.arrow((6.25, out + 0.28), (7.05, low - 0.25), color="accent", dash="dashed", width=1.1)
    c.arrow((7.55, low), (10.0, low), width=1.0)
    c.label((8.9, low), "G", pos="above")
    c.arrow((6.5, out), (9.8, out), color="muted", width=0.8)
    c.label((8.9, out), "G", pos="above", color="muted")
