"""A7, Chapter 12, fig:flt-local. Fibre dimensions of two finitely generated modules over Z.

A module with g generators and the relation matrix R has the fibre dimension g - rank(R) over every prime. The program
computes it for Z^2 (no relations) and for Z + Z/3 (the relation (0, 3)), over Q and over F_p.
"""

from mhb.figlib import WIDE, figure

PRIMES = (2, 3, 5, 7)


def fibre_dimension(gens, relation, p):
    """relation is one row of integers or None; p = 0 stands for the generic point."""
    if relation is None:
        return gens
    return gens - (any(relation) if p == 0 else any(r % p for r in relation))


FREE = {p: fibre_dimension(2, None, p) for p in PRIMES + (0,)}
MIXED = {p: fibre_dimension(2, (0, 3), p) for p in PRIMES + (0,)}
assert set(FREE.values()) == {2}
assert MIXED == {2: 1, 3: 2, 5: 1, 7: 1, 0: 1}

ALT = ("Two panels, each with a horizontal line for Spec Z that carries the points (2), (3), (5), (7), three dots and the "
       "generic point (0). Above each point stand as many filled dots as the dimension of the fibre. Left, for A squared: two dots over every "
       "point. Right, for Z + Z/3: two dots over (3) and one dot over every other point.")


def panel(c, dims, name):
    c.segment((-0.4, 0), (5.4, 0), color="muted", width=0.7)
    for i, p in enumerate(PRIMES + (0,)):
        x = i if p else 5
        c.tick((x, 0), color="muted")
        c.label((x, -0.08), f"({p})", pos="below", size="footnotesize")
        for h in range(dims[p]):
            c.point((x, 0.6 + 0.6 * h), color="accent", r=2.2)
        c.label((x, 1.62), str(dims[p]), pos="above", size="footnotesize")
    c.label((4, -0.08), r"\dots", pos="below", size="footnotesize")
    c.label((2.5, -1.0), name, pos="center", size="footnotesize")


@figure("a7-flt-local", size=(WIDE * 0.95, 1.9), panels=2, alt=ALT)
def local(left, right):
    panel(left, FREE, r"M = A^2,\ A = \mathbb{Z}")
    panel(right, MIXED, r"M = \mathbb{Z} \oplus \mathbb{Z}/3")
