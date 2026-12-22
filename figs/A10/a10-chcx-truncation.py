"""A10, Chapter 1, fig:chcx-truncation. A complex with terms in the degrees 0 to 3 and its truncations at 1.

Rows: tau^{<=1} C, C and tau^{>=1} C, over the same degrees. A coloured dot under a term marks a degree in which the
cohomology may be nonzero. The program computes the cohomology of the truncations of a complex of vector spaces from
dimensions and checks which degrees keep it.
"""

from mhb.figlib import FULL, figure

dims, ranks = [2, 5, 4, 2], [1, 2, 1, 0]


def coh(ds, rs):
    return [ds[i] - rs[i] - (rs[i - 1] if i else 0) for i in range(4)]


H = coh(dims, ranks)
z1 = dims[1] - ranks[1]
low = coh([dims[0], z1, 0, 0], [ranks[0], 0, 0, 0])
high = coh([0, dims[1] - ranks[0], dims[2], dims[3]], [0, ranks[1], ranks[2], 0])
assert all(H) and low == [H[0], H[1], 0, 0] and high == [0, H[1], H[2], H[3]]

ALT = ("Three rows over the degrees 0 to 3. The middle row is C with four terms. The upper row is the truncation "
       "below 1, with the terms C in degree 0, the cocycles in degree 1 and then 0. The lower row is the truncation "
       "above 1, with 0, then the quotient of C in degree 1 by the coboundaries, and then the terms of C. Dots mark "
       "the degrees 0 and 1 in the upper row, all four degrees in the middle row, and 1, 2 and 3 in the lower row.")

DX = 1.55
ROWS = [(2.4, r"\tau^{\leq 1}C", ["C^0", "Z^1", "0", "0"], low),
        (1.2, "C", ["C^0", "C^1", "C^2", "C^3"], H),
        (0.0, r"\tau^{\geq 1}C", ["0", "C^1/B^1", "C^2", "C^3"], high)]


@figure("a10-chcx-truncation", size=(FULL, 2.8), alt=ALT)
def truncation(c):
    half = {"C^1/B^1": 0.48}
    for y, name, terms, h in ROWS:
        c.label((-1.0, y), name, pos="center")
        for i, t in enumerate(terms):
            new = t in ("Z^1", "C^1/B^1")
            c.label((i * DX, y), t, pos="center", color="accent" if new else ("muted" if t == "0" else "ink"))
            if h[i]:
                c.point((i * DX, y - 0.3), r=2.3, color="accent")
            if i < 3:
                a, b = half.get(t, 0.28), half.get(terms[i + 1], 0.28)
                c.arrow((i * DX + a, y), ((i + 1) * DX - b, y), color="ink", width=0.6)
    for y in (2.4, 1.2):
        for i in range(4):
            c.arrow((i * DX, y - 0.45), (i * DX, y - 0.95), color="muted", width=0.5)
