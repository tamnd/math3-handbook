"""A2, Chapter 7, fig:rcf-smith-diagonal. A 3 x 4 matrix in Smith form, d_1 = 1, d_2 = x, d_3 = x^2 (x + 1).

The diagonal entries are joined by arrows, one for each divisibility d_j | d_{j+1}. At the right of row j is the gcd
D_j = d_1 ... d_j of the j x j minors. The method: the program keeps each polynomial as a list of integer
coefficients, checks the divisibilities by long division, and forms the products D_j.
"""

from mhb.figlib import WIDE, figure


def mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def rem(p, q):
    """The remainder of p by the monic q, coefficients lowest degree first."""
    p = list(p)
    while len(p) >= len(q):
        c, s = p[-1], len(p) - len(q)
        for i, b in enumerate(q):
            p[s + i] -= c * b
        p.pop()
        while p and p[-1] == 0:
            p.pop()
    return p


D = [[1], [0, 1], [0, 0, 1, 1]]                         # 1, x, x^2 (x + 1) = x^3 + x^2
assert not rem(D[1], D[0]) and not rem(D[2], D[1])
G = [D[0], mul(D[0], D[1]), mul(mul(D[0], D[1]), D[2])]
assert G[1] == [0, 1] and G[2] == [0, 0, 0, 1, 1]      # D_2 = x, D_3 = x^3 (x + 1)
DIAG = ["1", "x", "x^2(x+1)"]
GCD = ["D_1 = 1", "D_2 = x", "D_3 = x^3(x+1)"]

ALT = ("A 3 by 4 grid. The diagonal holds 1, x, and x squared times x plus 1, shaded; all the other entries are 0. "
       "Arrows go from 1 to x, labelled d1 divides d2, and from x to x squared times x plus 1, labelled d2 divides "
       "d3. At the right of the rows: D1 = 1, D2 = x, D3 = x cubed times x plus 1.")

SX, SY = 0.95, 0.5


@figure("a2-rcf-smith-diagonal", size=(WIDE, 1.9), alt=ALT)
def smith_diagonal(c):
    c.polygon([(0, 0), (4 * SX, 0), (4 * SX, -3 * SY), (0, -3 * SY)], color="muted", width=0.4)
    for i in range(3):
        for j in range(4):
            ctr = ((j + 0.5) * SX, -(i + 0.5) * SY)
            if i == j:
                c.region([(j * SX, -i * SY), ((j + 1) * SX, -i * SY), ((j + 1) * SX, -(i + 1) * SY),
                          (j * SX, -(i + 1) * SY)], color="accent")
                c.label(ctr, DIAG[i], pos="center", size="footnotesize")
            else:
                c.label(ctr, "0", pos="center", size="scriptsize", color="muted")
    for i in range(2):
        p = ((i + 0.5) * SX - 0.05, -(i + 0.85) * SY)
        q = ((i + 1.5) * SX - 0.3, -(i + 1.5) * SY)
        c.arrow(p, q, color="accent", label=rf"d_{i + 1} \mid d_{i + 2}", pos="above right", at=0.55)
    for i in range(3):
        c.label((4 * SX, -(i + 0.5) * SY), GCD[i], pos="right", size="footnotesize", color="muted", gap=8)
