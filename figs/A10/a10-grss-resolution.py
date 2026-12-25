"""A10, Chapter 10, fig:grss-resolution. The three pieces of the objects in a row of a Cartan-Eilenberg resolution."""

from mhb.figlib import FULL, figure

# The pieces of the box number p from below: coboundaries at p, cohomology at p, coboundaries at p + 1.
PIECES = {p: [("B", p), ("H", p), ("B", p + 1)] for p in range(3)}
D = [((p, 2), (p + 1, 0)) for p in range(2)]
assert all(PIECES[a][i] == PIECES[b][j] for (a, i), (b, j) in D)
assert all(not any(s == t for _, t in D) for s, _ in D)  # the composite of two arrows is 0

ALT = ("Three boxes in a row for the objects I with the upper indices p minus 1, p and p plus 1, and q. Each box has three "
       "pieces: at the bottom J B with the index of the box, in the middle, shaded, J H with the index of the box, and at "
       "the top J B with the next index. A colored arrow goes from the top piece of the first box to the bottom piece of "
       "the second box, and another one from the top piece of the second box to the bottom piece of the third box.")
NAME = {0: "p-1", 1: "p", 2: "p+1", 3: "p+2"}
W, H, STEP = 1.9, 0.75, 3.7


@figure("a10-grss-resolution", size=(FULL, 2.0), alt=ALT)
def resolution(c):
    for p in range(3):
        x = STEP * p
        c.region([(x, H), (x + W, H), (x + W, 2 * H), (x, 2 * H)], k=0.8)
        for i, (kind, n) in enumerate(PIECES[p]):
            c.polygon([(x, H * i), (x + W, H * i), (x + W, H * (i + 1)), (x, H * (i + 1))], width=0.8)
            c.label((x + W / 2, H * (i + 0.5)), f"J_{kind}^{{{NAME[n]},q}}", pos="center", size="small")
        c.label((x + W / 2, -0.4), f"I^{{{NAME[p]},q}}", pos="center")
    for (a, i), (b, j) in D:
        c.arrow((STEP * a + W + 0.08, H * (i + 0.5)), (STEP * b - 0.08, H * (j + 0.5)), color="accent", width=1.2)
        c.label((STEP * a + W + 1.1, H * 1.95), "d_I", pos="center", color="accent", size="small")
