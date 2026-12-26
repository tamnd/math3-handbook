"""A10, Chapter 13, fig:tdrf-dual. The dual of the complex of Z/n is its mirror image at degree 0.

The program forms the dual of a complex Z -> Z with the sign -(-1)^i of the Hom complex, twice. The second
dual has the map -n, and the evaluation map of the text is an isomorphism with the signs -1 and 1.
"""

from mhb.figlib import FULL, figure


def dual(low, n):
    """The dual of the complex n: Z -> Z in the degrees low, low + 1. The term of degree i is Hom(P^(-i), Z)."""
    new = -(low + 1)
    return new, -((-1) ** new) * n


assert dual(-1, 5) == (0, -5) and dual(*dual(-1, 5)) == (-1, -5)
EV = {i: (-1) ** (i * -i) for i in (-1, 0)}                           # the sign (-1)^(|p||xi|) with |xi| = -|p|
assert EV[0] * 5 == -5 * EV[-1]

ALT = ("Three columns for the degrees -1, 0 and 1, with a dashed vertical mirror line at 0. In the upper row the "
       "complex P has the terms Z in the degrees -1 and 0 and the map n. In the lower row the dual complex has the "
       "terms Z in the degrees 0 and 1 and the map -n. A thin gray line joins the term in degree -1 above to its "
       "mirror image in degree 1 below. The term Z in degree 0 above and the term Z in degree 1 below have a frame "
       "and the label Z/n.")
W, H = 2.7, 1.55


@figure("a10-tdrf-dual", size=(0.85 * FULL, 1.95), alt=ALT)
def dual_complex(c):
    for y0, y1 in ((-0.75, -0.25), (0.25, H - 0.3), (H + 0.3, H + 0.8)):
        c.segment((0, y0), (0, y1), color="muted", dash="dashed", width=0.8)
    for i in (-1, 0, 1):
        c.label((i * W, H + 0.85), str(i), pos="above", color="muted", size="small")
    c.segment((-W + 0.25, H - 0.17), (W - 0.27, 0.17), color="light", width=0.8)
    for low, n, y, name in ((-1, "n", H, "P"), (0, "-n", 0, r"P^\vee")):
        a, b = low * W, (low + 1) * W
        c.region([(b - 0.3, y - 0.3), (b + 0.3, y - 0.3), (b + 0.3, y + 0.3), (b - 0.3, y + 0.3)], color="accent",
                 k=0.85, edge="accent", width=0.8)
        for x in (a, b):
            c.label((x, y), r"\mathbb{Z}", pos="center")
        c.arrow((a + 0.3, y), (b - 0.4, y), width=1.0)
        c.label(((a + b) / 2, y), n, pos="above" if y else "below")
        c.label((b + 0.3, y), r"\mathbb{Z}/n", pos="right", color="accent", size="small", gap=4)
        c.label((-W - 1.0, y), name, pos="left")
