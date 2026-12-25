"""A10, Chapter 1, fig:chcx-cover. A lift after a cover, in general and for Z/4 -> Z/2.

Left: the square Y -> A over X -> B with f epi and p epi, and no arrow from X to A. Right: the same square for
f: Z/4 -> Z/2 and x the identity of Z/2, with Y = Z/4, p = f and y the identity. The program lists the homomorphisms
Z/2 -> Z/4 and checks that none of them lifts the identity, and that the square on the right commutes.
"""

from mhb.figlib import FULL, figure

lifts = [a for a in range(4) if (2 * a) % 4 == 0 and a % 2 == 1]   # the images of 1 under Z/2 -> Z/4 over 1
assert lifts == []
assert all((1 * n) % 2 == n % 2 for n in range(4))                 # f y = x p

ALT = ("Two squares. Left: Y at the top left with a dashed arrow y to A at the top right, an arrow p with a double "
       "head down to X, an arrow f with a double head from A down to B, and an arrow x from X to B. Right: the same "
       "square with Z/4 in both upper corners, Z/2 in both lower corners, the identity on top and at the bottom, and "
       "the reduction on both sides.")


def square(c, x0, names, maps):
    w, h, g = 1.7, 1.3, 0.3
    a, b, x, y = (x0 + w, h), (x0 + w, 0.0), (x0, 0.0), (x0, h)
    for p, n in zip((y, a, x, b), names):
        c.label(p, n, pos="center", color="accent" if p == y else "ink")
    c.arrow((x0 + g, h), (x0 + w - g, h), color="accent", width=0.7, dash="dashed", label=maps[0], pos="above", at=0.5)
    c.arrow((x0 + g, 0), (x0 + w - g, 0), color="ink", width=0.7, label=maps[3], pos="below", at=0.5)
    for q, m, s in (((x0, "accent"), maps[1], "left"), ((x0 + w, "ink"), maps[2], "right")):
        for end in (0.32, 0.22):
            c.arrow((q[0], h - 0.22), (q[0], end), color=q[1], width=0.7)
        c.label((q[0] + (-0.06 if s == "left" else 0.06), h / 2), m, pos=s, color=q[1])


@figure("a10-chcx-cover", size=(FULL, 1.9), alt=ALT)
def cover(c):
    square(c, 0.0, ("Y", "A", "X", "B"), ("y", "p", "f", "x"))
    square(c, 3.4, (r"\mathbb{Z}/4", r"\mathbb{Z}/4", r"\mathbb{Z}/2", r"\mathbb{Z}/2"), ("1", "p", "f", "1"))
