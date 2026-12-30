"""F12, Chapter 5, fig:cnin-kuttaka. The first process of Paramesvara's example in Clark 1930, pp. 44-45: the
kuttaka for 8x - 29y = 4. Left: the reciprocal division of 29 by 8, which stops at the remainder 1, and the assumed
number 6 with 1 * 6 - 2 * 1 = 4. Right: the chain of the quotients 3, 1, 1, 1 with 6 and 1 below them, and the
numbers built from the bottom up. The program runs the division and the chain and checks the top number 73, the agra
73 - 2 * 29 = 15, and that 8 * 15 - 29 * 4 = 4."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure  # noqa: E402

A, B, C = 8, 29, 4
# Reciprocal division r[i-1] = q[i+1] r[i] + r[i+1], run until the remainder is 1, as in the source.
r, q = [B, A], []
while r[-1] != 1:
    q.append(r[-2] // r[-1])
    r.append(r[-2] % r[-1])
assert q == [3, 1, 1, 1] and r == [29, 8, 5, 3, 2, 1]
K = len(q)  # the last remainder is r_K, stored at r[K + 1]
MATI, S = 6, 1
assert r[K + 1] * MATI - r[K] * S == (-1) ** K * C
u = [MATI, S]
for qi in reversed(q):
    u.insert(0, qi * u[0] + u[1])
assert u == [73, 20, 13, 7, 6, 1]
assert A * u[0] - B * u[1] == C
X = u[0] % B
assert X == 15 and (A * X - C) % B == 0 and (A * X - C) // B == 4

H = 0.32
DIV = [f"{r[i]} = {q[i]} \\cdot {r[i + 1]} + {r[i + 2]}" for i in range(K)]
CHAIN = q + [MATI, S]
RULE = [f"{u[i]} = {q[i]} \\cdot {u[i + 1]} + {u[i + 2]}" for i in range(K)]

ALT = ("Two tables side by side. On the left, under the heading reciprocal division, four lines read 29 = 3 times 8 "
       "plus 5, 8 = 1 times 5 plus 3, 5 = 1 times 3 plus 2, and 3 = 1 times 2 plus 1. Below them is the line 1 times "
       "6 minus 2 times 1 = 4, for the assumed number 6. On the right, under the heading chain, a column holds 3, 1, "
       "1, 1, 6, 1 and a second column holds 73, 20, 13, 7, 6, 1. Beside the first four numbers of the second column "
       "are the rules 73 = 3 times 20 plus 13, 20 = 1 times 13 plus 7, 13 = 1 times 7 plus 6, and 7 = 1 times 6 plus "
       "1. An arrow points up along the second column. At the foot is the line 73 = 2 times 29 plus 15.")


@figure("f12-cnin-kuttaka", size=(4.25, 2.0), aspect="equal", alt=ALT)
def draw(c):
    top = 6 * H
    c.text((0.9, top + H), "reciprocal division", size="footnotesize")
    c.text((3.0, top + H), "chain", size="footnotesize")
    for i, line in enumerate(DIV):
        c.label((1.7, top - i * H), line, pos="left", size="footnotesize", gap=0)
    c.label((1.7, top - K * H), f"1 \\cdot {MATI} - 2 \\cdot {S} = {C}", pos="left", size="footnotesize", gap=0)
    for i, (qi, ui) in enumerate(zip(CHAIN, u)):
        y = top - i * H
        c.label((2.7, y), str(qi), pos="center", size="footnotesize", math=True)
        c.label((3.3, y), str(ui), pos="center", size="footnotesize", math=True)
    for i, line in enumerate(RULE):
        c.label((3.75, top - i * H), line, pos="right", size="footnotesize", gap=0, color="muted")
    c.arrow((3.55, top - 5 * H), (3.55, top - 0.2 * H), color="accent")
    c.label((3.3, top - 6.4 * H), f"73 = 2 \\cdot 29 + {X}", pos="center", size="footnotesize")
