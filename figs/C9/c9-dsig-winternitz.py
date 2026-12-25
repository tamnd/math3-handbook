"""C9, Chapter 8, fig:dsig-winternitz. Winternitz chains with a checksum, for w = 4 and three message digits.

Each message has three digits in base 4. The checksum C = sum(3 - a_i) is at most 9 and is written with two digits in
base 4, so there are five chains. The program checks all 64 messages: for two different messages a and a', some
coordinate of v(a') is smaller than the same coordinate of v(a), so no message dominates another. It draws the
chains and the points that the digits (2, 0, 3) open.
"""

from itertools import product
from math import ceil, floor, log2

from mhb.figlib import figure

W, L1 = 4, 3
L2 = floor(log2(L1 * (W - 1)) / log2(W)) + 1
assert L2 == 2


def digits(a):
    c = sum(W - 1 - d for d in a)
    return tuple(a) + tuple((c // W ** k) % W for k in reversed(range(L2)))


MSGS = list(product(range(W), repeat=L1))
V = {a: digits(a) for a in MSGS}
for a in MSGS:
    for b in MSGS:
        if a != b:
            assert any(V[b][i] < V[a][i] for i in range(L1 + L2)), (a, b)
A = (2, 0, 3)
assert V[A] == (2, 0, 3, 1, 0)
assert ceil(8 * 32 / log2(16)) == 64 and floor(log2(64 * 15) / log2(16)) + 1 == 3

ALT = ("Five rows of four dots joined by arrows to the right: the chains from the secret value on the left to the "
       "public end on the right. The first three rows are message digits, the last two checksum digits, set apart by a "
       "gap. In each row one dot is marked: positions 2, 0 and 3 in the message rows, and 1 and 0 in the checksum "
       "rows.")


@figure("c9-dsig-winternitz", size=(4.2, 2.5), aspect="auto", alt=ALT)
def winternitz(c):
    c.view(-2.6, 8.4, -1.1, 6.2)
    for r, d in enumerate(V[A]):
        y = 5.2 - r * 1.1 - (0.5 if r >= L1 else 0.0)
        name = f"a_{r + 1} = {d}"
        c.label((-0.4, y), name, pos="left", size="footnotesize")
        for j in range(W):
            x = j * 2.2
            if j < W - 1:
                c.arrow((x + 0.25, y), (x + 1.95, y), color="muted", width=0.5)
            c.point((x, y), color="accent" if j == d else "light", r=2.6 if j == d else 1.8)
    for j, t in enumerate(("x_i", "f(x_i)", "f^2(x_i)", "f^3(x_i) = y_i")):
        c.label((j * 2.2, -0.5), t, pos="center", size="footnotesize")
