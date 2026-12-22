"""A10, Chapter 1, fig:chcx-homotopy. A homotopy as diagonal arrows between two complexes.

Rows: A^{i-1} -> A^i -> A^{i+1} and B^{i-1} -> B^i -> B^{i+1}. The vertical arrow in the middle is f^i - g^i. The
diagonals s^i: A^i -> B^{i-1} and s^{i+1}: A^{i+1} -> B^i are coloured, and so are the two paths whose sum is
f^i - g^i. The program checks the identity 1 - g = ds + sd for the triangle, the example of the text.
"""

from mhb.figlib import FULL, figure


def add(*vs):
    r = {}
    for v in vs:
        for k, x in v.items():
            r[k] = r.get(k, 0) + x
    return {k: x for k, x in r.items() if x}


def lin(m, v):
    return add(*({k: x * y for k, y in m.get(b, {}).items()} for b, x in v.items()))


d = {"e01": {"v1": 1, "v0": -1}, "e02": {"v2": 1, "v0": -1}, "e12": {"v2": 1, "v1": -1},
     "f": {"e12": 1, "e02": -1, "e01": 1}}
s = {"v1": {"e01": 1}, "v2": {"e02": 1}, "e12": {"f": 1}}
g = {v: {"v0": 1} for v in ("v0", "v1", "v2")}
for b in ("v0", "v1", "v2", "e01", "e02", "e12", "f"):
    left = add({b: 1}, {k: -x for k, x in g.get(b, {}).items()})
    assert left == add(lin(d, s.get(b, {})), lin(s, d.get(b, {})))

ALT = ("Two rows of three terms joined by horizontal arrows d, the upper row for A and the lower row for B, in the "
       "degrees i minus 1, i and i plus 1. A vertical arrow in the middle is the difference of f and g. Two coloured "
       "diagonal arrows go down to the left: from A in degree i to B in degree i minus 1, and from A in degree i plus "
       "1 to B in degree i.")

X = [0.0, 2.2, 4.4]
YA, YB = 1.4, 0.0
G = 0.36


@figure("a10-chcx-homotopy", size=(FULL, 2.0), alt=ALT)
def homotopy(c):
    for x, n in zip(X, ("{i-1}", "i", "{i+1}")):
        c.label((x, YA), f"A^{n}", pos="center")
        c.label((x, YB), f"B^{n}", pos="center")
    for y, col in ((YA, (1,)), (YB, (0,))):
        for k in (0, 1):
            on = k in col
            c.arrow((X[k] + G, y), (X[k + 1] - G, y), color="accent" if on else "muted", width=0.8 if on else 0.6,
                    label="d", pos="above" if y == YA else "below", at=0.5)
        c.arrow((X[0] - 1.0, y), (X[0] - G, y), color="muted", width=0.6)
        c.arrow((X[2] + G, y), (X[2] + 1.0, y), color="muted", width=0.6)
    c.arrow((X[1], YA - 0.22), (X[1], YB + 0.22), color="ink", width=0.8, label="f^i - g^i", pos="right", at=0.3)
    for k, n in ((1, "s^i"), (2, "s^{i+1}")):
        c.arrow((X[k] - 0.26, YA - 0.2), (X[k - 1] + 0.26, YB + 0.2), color="accent", width=0.8, label=n,
                pos="above left", at=0.55)
