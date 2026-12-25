"""A10, Chapter 11, fig:tria-opening. The projection from the cone of 2, its double, and a homotopy to 0.

The program looks for the integer s of a homotopy from 0 to n times the projection, for n = 1 and n = 2.
"""

from mhb.figlib import FULL, figure

FOUND = {n: [s for s in range(-9, 10) if 2 * s == n] for n in (1, 2)}
assert FOUND == {1: [], 2: [1]}

ALT = ("Two diagrams. Each one has the complex P in the upper row, with the terms Z and Z and the map 2, and the "
       "complex Z[1] in the lower row, with the terms Z and 0. On the left the vertical map is 1, and a dashed gray "
       "diagonal arrow from the second Z of P has the label 2s = 1 with a question mark. On the right the vertical "
       "map is 2, and the diagonal arrow is colored and has the label s = 1.")
W, H, STEP = 2.6, 1.7, 5.0


@figure("a10-tria-opening", size=(0.9 * FULL, 1.75), alt=ALT)
def opening(c):
    for k, n in enumerate((1, 2)):
        x = k * STEP
        top, end = [(x, H), (x + W, H)], [(x, 0), (x + W, 0)]
        for p in top + end[:1]:
            c.label(p, r"\mathbb{Z}", pos="center")
        c.label(end[1], "0", pos="center")
        c.arrow((x + 0.3, H), (x + W - 0.3, H), label="2", at=0.5, pos="above")
        c.arrow((x + 0.3, 0), (x + W - 0.3, 0))
        c.arrow((x, H - 0.3), (x, 0.3), label=str(n), at=0.5, pos="left")
        c.arrow((x + W, H - 0.3), (x + W, 0.3))
        ok = bool(FOUND[n])
        c.arrow((x + W - 0.27, H - 0.2), (x + 0.27, 0.2), color="accent" if ok else "muted",
                dash="solid" if ok else "dashed", width=1.1 if ok else 0.8)
        c.label((x + W / 2 + 0.05, H / 2 - 0.08), "s = 1" if ok else r"2s = 1\,?", pos="below right", size="small",
                color="accent" if ok else "muted")
        c.label((x - 0.75, H), "P", pos="left", color="muted")
        c.label((x - 0.75, 0), r"\mathbb{Z}[1]", pos="left", color="muted")
