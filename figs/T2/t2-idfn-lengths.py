"""T2, Chapter 3, fig:idfn-lengths. The prime factors of (6) and of (21) in Z[sqrt(-5)] and the irreducible numbers between.

A prime of degree 1 over p is Z p + Z (b + s) with b^2 + 5 = 0 mod p. An element g belongs to the edge between two such
primes when its norm is the product of the two norms and it lies in both (in the square for one prime taken twice). The
program checks all twelve edges, that no prime here is principal, and the products of opposite edges.
"""

from mhb.figlib import FULL, figure

P2, P3, P3B, P7, P7B = (2, 1), (3, 1), (3, 2), (7, 3), (7, 4)


def member(p, g):
    return (g[0] - g[1] * p[1]) % p[0] == 0


def norm(g):
    return g[0] ** 2 + 5 * g[1] ** 2


def mul(x, y):
    return (x[0] * y[0] - 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def edge(p, q, g):
    if p == q:                                           # p2^2 = (2)
        return p == P2 and g == (2, 0)
    return norm(g) == p[0] * q[0] and member(p, g) and member(q, g)


assert all((b * b + 5) % p == 0 for p, b in (P2, P3, P3B, P7, P7B))
sq = [mul(x, y) for x in ((2, 0), (1, 1)) for y in ((2, 0), (1, 1))]
assert all(x[0] % 2 == x[1] % 2 == 0 for x in sq) and norm((2, 0)) == 4
assert not [1 for a in range(-3, 4) for b in range(-1, 2) if norm((a, b)) in (2, 3, 7)]

# corners: top left, top right, bottom left, bottom right; edges as (corner, corner, element)
SIX = ((P2, P2, P3, P3B), ((0, 1, (2, 0)), (2, 3, (3, 0)), (0, 2, (1, 1)), (1, 3, (1, -1)),
                           (0, 3, (1, -1)), (1, 2, (1, 1))), 6)
TWENTYONE = ((P3, P3B, P7B, P7), ((0, 1, (3, 0)), (2, 3, (7, 0)), (0, 2, (4, 1)), (1, 3, (4, -1)),
                                  (0, 3, (1, -2)), (1, 2, (1, 2))), 21)
for corner, edges, n in (SIX, TWENTYONE):
    assert all(edge(corner[i], corner[j], g) for i, j, g in edges)
    for k in (0, 2, 4):
        assert mul(edges[k][2], edges[k + 1][2]) == (n, 0)

NAMES = {P2: r"\mathfrak{p}_2", P3: r"\mathfrak{p}_3", P3B: r"\mathfrak{p}_3'", P7: r"\mathfrak{p}_7",
         P7B: r"\mathfrak{p}_7'"}


def tex(g):
    a, b = g
    if b == 0:
        return str(a)
    return f"{a} {'+' if b > 0 else '-'} {'' if abs(b) == 1 else abs(b)}" + r"\sqrt{-5}"


ALT = ("Two squares with their diagonals. The corners of the left one are p2, p2, p3, p3'. Its sides are 2, 3, "
       "1 + sqrt(-5) and 1 - sqrt(-5), and its diagonals are 1 - sqrt(-5) and 1 + sqrt(-5). The corners of the right "
       "one are p3, p3', p7', p7. Its sides are 3, 7, 4 + sqrt(-5) and 4 - sqrt(-5), and its diagonals are "
       "1 - 2 sqrt(-5) and 1 + 2 sqrt(-5). Opposite sides have the same line style, and so have the two diagonals.")


@figure("t2-idfn-lengths", size=(FULL, 2.3), panels=2, alt=ALT)
def plot(*cs):
    at = ((0, 3), (4, 3), (0, 0), (4, 0))
    style = (("accent", "solid", 1.2), ("ink", "dashed", 0.9), ("ink", "solid", 0.8))
    for c, (corner, edges, n) in zip(cs, (SIX, TWENTYONE)):
        for k, (i, j, g) in enumerate(edges):
            color, dash, width = style[k // 2]
            c.segment(at[i], at[j], color=color, dash=dash, width=width)
            (x0, y0), (x1, y1) = at[i], at[j]
            if k < 4:
                c.label(((x0 + x1) / 2, (y0 + y1) / 2), tex(g), pos=("above", "below", "left", "right")[k],
                        size="scriptsize", color=color, gap=3)
            else:                                        # above the first diagonal, below the second one
                t = 0.2 if k == 4 else 0.8
                c.label((x0 + t * (x1 - x0), y0 + t * (y1 - y0)), tex(g), pos=("above right", "below right")[k - 4],
                        size="scriptsize", color=color, gap=1.5)
        for m, p in enumerate(corner):
            c.point(at[m], NAMES[p], pos=("above left", "above right", "below left", "below right")[m],
                    size="footnotesize", r=2.0)
        c.caption = f"$({n})$"
