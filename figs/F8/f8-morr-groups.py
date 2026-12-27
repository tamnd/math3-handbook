"""F8, Chapter 10, fig:morr-groups. A chain of definable subgroups with the pairs (rank, degree).

The chain is C* x C* > C* x mu_6 > C* x mu_3 > C* x 1 > 1 x 1. A group C* x mu_m has rank 1 and degree m. The program
checks that each pair is smaller than the one before in the order that looks at the rank first, and that a step of
finite index m divides the degree by m.
"""

from mhb.figlib import FULL, figure, tint

CHAIN = [(2, 1), (1, 6), (1, 3), (1, 1), (0, 1)]
INDEX = [None, 2, 3, None]
for (r0, d0), (r1, d1), m in zip(CHAIN, CHAIN[1:], INDEX):
    assert (r1, d1) < (r0, d0)
    assert (r1 < r0) if m is None else (r1 == r0 and d0 == m * d1)

ALT = ("Five nested boxes. From the outside to the inside they have the labels (2, 1), (1, 6), (1, 3), (1, 1) and "
       "(0, 1), the pairs of rank and degree. The inner box is a dot.")


@figure("f8-morr-groups", size=(FULL * 0.8, 2.3), alt=ALT)
def groups(c):
    x0, y0, x1, y1 = 0.0, 0.0, 7.2, 3.4
    shades = [0.94, 0.86, 0.76, 0.64]
    for k, (r, d) in enumerate(CHAIN[:-1]):
        c.rounded_rect(x0, y0, x1, y1, 0.2, fill=tint("accent", shades[k]), color="ink", width=0.7)
        c.label((x0 + 0.62, (y0 + y1) / 2), f"({r}, {d})", pos="center", size="small")
        x0, y0, x1, y1 = x0 + 1.3, y0 + 0.36, x1 - 0.3, y1 - 0.36
    x, y = x0 + 0.75, (y0 + y1) / 2
    c.point((x, y), r=2.4)
    c.label((x, y), f"({CHAIN[-1][0]}, {CHAIN[-1][1]})", pos="above", size="small", gap=4)
