"""A10, Chapter 2, fig:lexh-zigzag. The path c, b, db, a of the connecting morphism.

The grid has the terms of A, B and C in the degrees i and i + 1. The program runs the chase for ex:lexh-chase, with
Z/2 -> Z/4 -> Z/2 and multiplication by 2, and checks that the class of a does not depend on the lift.
"""

from mhb.figlib import FULL, figure

results = set()
for b in range(4):
    if b % 2 == 1:                       # g(b) = c = 1
        db = 2 * b % 4
        a = [x for x in range(2) if 2 * x % 4 == db]
        assert len(a) == 1
        results.add(a[0])
assert results == {1}

ALT = ("Two rows with the terms of A, B and C, the upper row in degree i and the lower row in degree i plus 1. Grey "
       "arrows are f and g in the rows and d in the columns. A colored path starts at c in the upper right corner, "
       "goes left to b, down to db and left to a in the lower left corner.")
DX, DY = 1.75, 1.2


@figure("a10-lexh-zigzag", size=(FULL, 2.3), alt=ALT)
def zigzag(c):
    for q, (y, up) in enumerate(((DY, "i"), (0, "i+1"))):
        for k, X in enumerate("ABC"):
            c.label((k * DX, y), f"{X}^{{{up}}}", pos="center", color="muted")
        for k, m in enumerate("fg"):
            c.arrow((k * DX + 0.3, y), ((k + 1) * DX - 0.3, y), color="muted", width=0.5, label=m,
                    pos="above" if q == 0 else "below", at=0.5)
    for k in range(3):
        c.arrow((k * DX, DY - 0.2), (k * DX, 0.2), color="muted", width=0.5, label="d" if k != 1 else None,
                pos="right" if k == 2 else "left", at=0.5)
    s = 0.24                             # the path runs inside the grid, beside the grey arrows
    P = {"c": (2 * DX - 0.12, DY - s), "b": (DX + s, DY - s), "db": (DX + s, 0.36), "a": (0.14, 0.36)}
    c.arrow((P["c"][0] - 0.12, P["c"][1]), (P["b"][0] + 0.16, P["b"][1]), color="accent", width=1.1)
    c.arrow((P["b"][0], P["b"][1] - 0.14), (P["db"][0], P["db"][1] + 0.14), color="accent", width=1.1)
    c.arrow((P["db"][0] - 0.2, P["db"][1]), (P["a"][0] + 0.12, P["a"][1]), color="accent", width=1.1)
    for name, p in P.items():
        c.label(p, name, pos="center", color="accent")
