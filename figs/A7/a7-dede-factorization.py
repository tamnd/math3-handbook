"""A7, Chapter 10, fig:dede-factorization. The two factorizations of 6 in Z[sqrt(-5)] as two groupings of P, P, Q, Q'.

The program multiplies the ideals through their generators and tests membership by congruences: P is a = b modulo 2, Q is
a = b modulo 3 and Q' is a = -b modulo 3. It checks (2) = P^2, (3) = QQ', (1 + sqrt(-5)) = PQ and (1 - sqrt(-5)) = PQ' by
norms: the number lies in both factors (or, for a power, all products are divisible by it), and the norms agree.
"""

from mhb.figlib import WIDE, figure


def mul(u, w):
    return (u[0] * w[0] - 5 * u[1] * w[1], u[0] * w[1] + u[1] * w[0])


def divides(d, u):
    n = d[0] ** 2 + 5 * d[1] ** 2
    x, y = mul(u, (d[0], -d[1]))
    return x % n == 0 and y % n == 0


GENS = {"P": [(2, 0), (1, 1)], "Q": [(3, 0), (1, 1)], "Q'": [(3, 0), (1, -1)]}
NORM = {"P": 2, "Q": 3, "Q'": 3}
PRODUCTS = {(2, 0): ("P", "P"), (3, 0): ("Q", "Q'"), (1, 1): ("P", "Q"), (1, -1): ("P", "Q'")}
for number, (a, b) in PRODUCTS.items():
    assert all(divides(number, mul(u, w)) for u in GENS[a] for w in GENS[b])      # the product lies in (number)
    assert number[0] ** 2 + 5 * number[1] ** 2 == NORM[a] * NORM[b]               # and has the same index
assert mul((2, 0), (3, 0)) == mul((1, 1), (1, -1)) == (6, 0)

ALT = ("Four points P, P, Q, Q' in the middle row. Upward, the two points P join at (2) and the points Q and Q' join at "
       "(3); then (2) and (3) join at (6). Downward, the first P and Q join at (1 + sqrt(-5)), the second P and Q' join "
       "at (1 - sqrt(-5)); then these two join at a second (6).")

COL, TWO = "accent", "series2"
XS = [0.0, 1.5, 3.0, 4.5]
NAMES = ["P", "P", "Q", "Q'"]


@figure("a7-dede-factorization", size=(WIDE, 2.7), alt=ALT)
def factorization(c):
    top, bottom = (2.25, 2.0), (2.25, -2.0)
    up = [((0.75, 1.1), (0, 1), "(2) = P^2", "left"), ((3.75, 1.1), (2, 3), "(3) = QQ'", "right")]
    down = [((0.75, -1.1), (0, 2), r"(1 + \sqrt{-5}) = PQ", "left"),
            ((3.75, -1.1), (1, 3), r"(1 - \sqrt{-5}) = PQ'", "right")]
    for end, joints, dash in ((top, up, "solid"), (bottom, down, "dashed")):
        for at, (i, j), name, pos in joints:
            for k in (i, j):
                c.segment((XS[k], 0), at, color=COL, width=0.8, dash=dash)
            c.segment(at, end, color=COL, width=0.8, dash=dash)
            c.point(at, name, pos=pos, color=COL, r=2.0, size="footnotesize")
        c.point(end, "(6)", pos="above" if end is top else "below", color=COL, r=2.4)
    for x, name, pos in zip(XS, NAMES, ("left", "above right", "above left", "right")):
        c.point((x, 0), name, pos=pos, color=COL, r=2.4)
