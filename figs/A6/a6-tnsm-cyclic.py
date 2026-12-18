"""A6, Chapter 5, fig:tnsm-cyclic. Z/4 (x) Z/6 = Z/2 as a grid of the 24 pure tensors a (x) b.

The rows are a = 0, 1, 2, 3 in Z/4 and the columns are b = 0, ..., 5 in Z/6. By prop:tnsm-cyclic-groups the pure
tensor a (x) b is ab (1 (x) 1), and 1 (x) 1 has order gcd(4, 6) = 2, so a (x) b is 1 (x) 1 when ab is odd and 0 when ab
is even. The program checks the count of each kind (6 and 18), that the class depends only on a mod 2 and b mod 2,
and that 2 = 1 * 6 - 1 * 4 is the Bezout relation used in the proof.
"""

from math import gcd

from mhb.figlib import FULL, figure

M, N = 4, 6
D = gcd(M, N)
assert D == 2 and 1 * N - 1 * M == D
CELL = {(a, b): (a * b) % D for a in range(M) for b in range(N)}
assert sum(CELL.values()) == 6 and list(CELL.values()).count(0) == 18
assert all(CELL[(a, b)] == ((a % 2) * (b % 2)) % 2 for a, b in CELL)
assert [(a, b) for (a, b), v in CELL.items() if v] == [(a, b) for a in (1, 3) for b in (1, 3, 5)]

ALT = ("A grid of 4 rows and 6 columns. The rows are labelled a equal to 0, 1, 2, 3 and the columns b equal to 0 to 5. "
       "Each cell is the pure tensor a tensor b in Z mod 4 tensor Z mod 6. The six cells with a and b both odd, at a "
       "equal to 1 or 3 and b equal to 1, 3 or 5, are shaded in the accent colour and marked 1 tensor 1. The other "
       "18 cells are white and marked 0. To the right: a tensor b equals ab times 1 tensor 1, and 2 times 1 tensor 1 "
       "equals 6 times 1 tensor 1 minus 4 times 1 tensor 1, which is 0.")

S = 0.62


@figure("a6-tnsm-cyclic", size=(FULL, 1.9), alt=ALT)
def cyclic(c):
    for (a, b), v in CELL.items():
        x0, y0 = b * S, -(a + 1) * S
        box = [(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)]
        if v:
            c.region(box, color="accent")
        c.path(box, closed=True, color="muted", width=0.4)
        c.label((x0 + S / 2, y0 + S / 2), r"1 \otimes 1" if v else "0", pos="center", gap=0, size="scriptsize",
                color="accent" if v else "muted")
    for b in range(N):
        c.label((b * S + S / 2, 0.22), f"b = {b}" if b == 0 else str(b), pos="center", gap=0, size="scriptsize")
    for a in range(M):
        c.label((-0.12, -(a + 0.5) * S), f"a = {a}" if a == 0 else str(a), pos="left", size="scriptsize")
    x = N * S + 0.6
    c.label((x, -0.6), r"a \otimes b = ab\,(1 \otimes 1)", pos="right", size="footnotesize")
    c.label((x, -1.25), r"2\,(1 \otimes 1) = 6\,(1 \otimes 1) - 4\,(1 \otimes 1) = 0", pos="right", size="footnotesize")
    c.label((x, -1.9), r"\mathbb{Z}/4 \otimes \mathbb{Z}/6 = \{0,\ 1 \otimes 1\} \cong \mathbb{Z}/2", pos="right",
            size="footnotesize", color="accent")
