"""A3, Chapter 8, fig:fab-crt-grid. Z/12 = Z/4 x Z/3, and Z/2 x Z/6 is not cyclic.

Left: the cells of a 4 by 3 grid stand for the pairs (a, b) of Z/4 x Z/3. The multiples k(1, 1) = (k mod 4, k mod 3) for
k = 0, ..., 11 step one cell right and one cell up, wrapping around, and they visit every cell once: the cell holds k.
Right: the same walk in the 2 by 6 grid of Z/2 x Z/6 comes back to (0, 0) after 6 steps and leaves six cells empty, since
gcd(2, 6) = 2. The program checks both walks.
"""

from mhb.figlib import FULL, figure


def walk(m, n):
    seen, out, k = set(), {}, 0
    while (k % m, k % n) not in seen:
        seen.add((k % m, k % n))
        out[(k % m, k % n)] = k
        k += 1
    return out


W1, W2 = walk(4, 3), walk(2, 6)
assert len(W1) == 12 and len(W2) == 6

ALT = ("Left: a grid of four columns and three rows; the cell in column a and row b holds the number k with k mod 4 = a "
       "and k mod 3 = b, and every number from 0 to 11 appears once. Right: a grid of two columns and six rows in which "
       "only six cells hold numbers, 0 to 5, and the other six are empty.")


def draw(c, m, n, w, cap):
    for a in range(m):
        for b in range(n):
            sq = [(a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1)]
            if (a, b) in w:
                c.region(sq, color="series1", k=0.8, edge="muted", width=0.4)
                c.label((a + 0.5, b + 0.5), str(w[(a, b)]), pos="center", size="footnotesize")
            else:
                c.polygon(sq, color="muted", width=0.4)
    for a in range(m):
        c.label((a + 0.5, -0.3), str(a), pos="center", size="scriptsize", color="muted")
    for b in range(n):
        c.label((-0.3, b + 0.5), str(b), pos="center", size="scriptsize", color="muted")
    c.caption = cap


@figure("a3-fab-crt-grid", size=(FULL, 2.3), panels=2, alt=ALT)
def crt(left, right):
    draw(left, 4, 3, W1, r"$k(1,1)$ in $\mathbb{Z}/4 \times \mathbb{Z}/3$")
    draw(right, 2, 6, W2, r"$k(1,1)$ in $\mathbb{Z}/2 \times \mathbb{Z}/6$")
