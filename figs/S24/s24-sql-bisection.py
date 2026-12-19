"""S24, Chapter 8, fig:sql-bisection (04-sql-growth.md).

The proof that an increasing sequence with an upper bound B has a limit. The sequence here is a_n = 2 - 1/n with
B = 3. Start with [a_1, B] = [1, 3]. At each step, halve the interval and keep the upper half if some term reaches
it, and the lower half if no term does. No term reaches 2, so the kept intervals are [1, 3], [1, 2], [1.5, 2], [1.75, 2]
and [1.875, 2]. They sit one inside the other and close in on the limit 2.
"""
from mhb.figlib import WIDE, figure

A = [2 - 1 / n for n in range(1, 200)]
L, U = 1.0, 3.0
KEPT = [(L, U)]
for _ in range(4):
    m = (L + U) / 2
    if any(a >= m for a in A):
        L = m
    else:
        U = m
    KEPT.append((L, U))
assert KEPT == [(1, 3), (1, 2), (1.5, 2), (1.75, 2), (1.875, 2)]

ALT = ("A number line from 0.8 to 3.2 with dots for the terms 1, 1.5, 1.67, 1.75, 1.8 and more, crowding towards 2 "
       "from the left. Below it, five thick bars, one under the other: from 1 to 3, from 1 to 2, from 1.5 to 2, from "
       "1.75 to 2 and from 1.875 to 2. A dashed vertical line at 2 passes through all of them.")


@figure("s24-sql-bisection", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def bisection(c):
    c.number_line(1, 3, step=0.5, y=0, every=2)
    for n in range(1, 40):
        c.point((2 - 1 / n, 0), color="accent", r=1.3)
    c.label((3, 0), "B", pos="above", size="footnotesize")
    for k, (lo, hi) in enumerate(KEPT):
        y = -0.55 - 0.4 * k
        c.segment((lo, y), (hi, y), color="ink", width=2.2)
    c.segment((2, -0.3), (2, -2.35), color="muted", dash="dashed")   # starts under the tick label 2
