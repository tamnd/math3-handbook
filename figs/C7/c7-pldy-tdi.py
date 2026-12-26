"""C7, Chapter 2, fig:pldy-tdi. The integer vectors of the cone of (1, 0) and (1, 2), with and without the row (1, 1).

The program lists the integer vectors (p, q) of the cone, 0 <= q <= 2p, with p <= 4 and q <= 5. It finds by search
which of them are sums of rows with nonnegative integer multipliers. With two rows these are exactly the vectors with
an even q, and with the third row (1, 1) all vectors are sums."""

from itertools import product

from mhb.figlib import FULL, figure

PM, QM = 4, 5
CONE = [(p, q) for p in range(PM + 1) for q in range(QM + 1) if q <= 2 * p]


def sums(rows):
    out = set()
    for y in product(range(PM + 1), repeat=len(rows)):
        out.add((sum(m * r[0] for m, r in zip(y, rows)), sum(m * r[1] for m, r in zip(y, rows))))
    return out


TWO, THREE = sums([(1, 0), (1, 2)]), sums([(1, 0), (1, 2), (1, 1)])
assert {v for v in CONE if v in TWO} == {v for v in CONE if v[1] % 2 == 0}
assert all(v in THREE for v in CONE)
assert all(v[1] <= 2 * v[0] for v in TWO | THREE)

ALT = ("Two panels with the same cone between the directions (1, 0) and (1, 2) and its integer vectors. (a) Vectors "
       "with an even second coordinate are filled dots, and vectors with an odd second coordinate are hollow "
       "squares. Two solid arrows are the rows (1, 0) and (1, 2). (b) A dashed arrow (1, 1) is added, and all "
       "vectors are filled dots.")


def cone(c, good):
    c.view(-0.5, 4.75, -0.6, 5.3)
    c.region([(0, 0), (4.4, 0), (4.4, 5.2), (2.6, 5.2)], color="accent", k=0.9)
    for v in CONE:
        if v in good:
            c.point(v, color="ink", r=1.7)
        else:
            s = 0.11
            x, y = v
            c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill="white", color="ink",
                      width=0.9)
    c.arrow((0, 0), (1, 0), color="accent", width=1.5)
    c.arrow((0, 0), (1, 2), color="accent", width=1.5)
    c.label((0.9, -0.05), "(1, 0)", pos="below", color="accent", size="footnotesize")
    c.label((0.92, 2.05), "(1, 2)", pos="above left", color="accent", size="footnotesize")


@figure("c7-pldy-tdi", size=(FULL, 2.9), panels=2, alt=ALT)
def tdi(a, b):
    cone(a, TWO)
    a.caption = "two rows"
    cone(b, THREE)
    b.arrow((0, 0), (1, 1), color="accent", width=1.5, dash="dashed")
    b.label((1.08, 0.98), "(1, 1)", pos="right", color="accent", size="footnotesize", halo=True)
    b.caption = "three rows"
