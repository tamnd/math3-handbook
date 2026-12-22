"""A10, Chapter 5, fig:exto-extension. An extension with its pullback and its pushout.

The program checks the two constructions on 0 -> Z/2 -> Z/4 -> Z/2 -> 0 with b: Z/2 -> Z/4, x -> 2x, and a = 0: both
middle terms have the order that an extension needs.
"""

from itertools import product

from mhb.figlib import FULL, figure

E, i, p = range(4), (lambda x: 2 * x % 4), (lambda e: e % 2)
pull = [(e, y) for e, y in product(E, range(2)) if p(e) == 0]                    # a = 0 on A' = Z/2
assert len(pull) == 2 * 2
push = {frozenset(((c + 2 * x) % 4, (e - i(x)) % 4) for x in range(2)) for c, e in product(range(4), E)}
assert len(push) == 4 * 2

ROWS = {2: ("0", "B", "E'", "A'", "0"), 1: ("0", "B", "E", "A", "0"), 0: ("0", "B'", "E''", "A", "0")}
ALT = ("Three rows, each a short exact sequence. The upper row is 0, B, E prime, A prime, 0. The middle row is 0, B,"
       " E, A, 0. The lower row is 0, B prime, E double prime, A, 0. Vertical maps go down. Double lines join the "
       "two groups B and the two groups A. The square with E prime, A prime, E and A is colored, and so is the "
       "square with B, E, B prime and E double prime.")
X, DY = (0, 1.0, 2.5, 4.0, 5.0), 0.95


@figure("a10-exto-extension", size=(FULL, 2.6), alt=ALT)
def extension(c):
    for (x0, x1), y in (((X[2], X[3]), 1), ((X[1], X[2]), 0)):
        c.region([(x0 + 0.3, y * DY + 0.24), (x1 - 0.3, y * DY + 0.24), (x1 - 0.3, y * DY + DY - 0.24),
                  (x0 + 0.3, y * DY + DY - 0.24)])
    for r, names in ROWS.items():
        for x, t in zip(X, names):
            c.label((x, r * DY), t, pos="center")
        for x0, x1 in zip(X, X[1:]):
            c.arrow((x0 + 0.26, r * DY), (x1 - 0.26, r * DY), width=0.8)
    for x, y, t in ((X[1], 1, ""), (X[2], 1, "-"), (X[3], 1, "a"), (X[1], 0, "b"), (X[2], 0, "-"), (X[3], 0, "")):
        y0, y1 = (y + 1) * DY - 0.2, y * DY + 0.2
        if t:
            c.arrow((x, y0), (x, y1), width=0.8)
            if t != "-":
                c.label((x, (y0 + y1) / 2), t, pos="right" if t == "a" else "left")
        else:
            for s in (-0.03, 0.03):
                c.segment((x + s, y0), (x + s, y1), width=0.8)
    c.label(((X[1] + X[2]) / 2, DY), "i", pos="above", size="small")
    c.label(((X[2] + X[3]) / 2, DY), "p", pos="below", size="small")
    for r, t in ((2, r"a^\ast\xi"), (1, r"\xi"), (0, r"b_\ast\xi")):
        c.label((-0.75, r * DY), t, pos="center", color="accent")
