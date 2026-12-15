"""S20, Chapter 7, fig:rcs-parity (04-rcs-patterns.md).

F_1 to F_18 in three rows of six: row r holds n = 6r + 1 to 6r + 6. A full dot marks an even F_n and an open dot an
odd one. The even numbers fall in the third and the sixth column, at n = 3, 6, 9, 12, 15, 18.
"""
from mhb.figlib import FULL, figure

F = [0, 1, 1]
while len(F) < 19:
    F.append(F[-1] + F[-2])
assert F[18] == 2584
EVEN = [n for n in range(1, 19) if F[n] % 2 == 0]
assert EVEN == [3, 6, 9, 12, 15, 18]
DX, DY = 1.6, 0.9


@figure("s20-rcs-parity", size=(FULL * 0.9, 1.7), alt="Eighteen dots in three rows of six, each with a Fibonacci number beside it: 1, 1, 2, 3, 5, 8 in the first row, 13 to 144 in the second and 233 to 2584 in the third. The dots for the even numbers 2, 8, 34, 144, 610 and 2584 are full and stand in the third and the sixth column. All other dots are open.")
def parity(c):
    for n in range(1, 19):
        r, k = divmod(n - 1, 6)
        p = (k * DX, -r * DY)
        even = F[n] % 2 == 0
        c.point(p, color="accent" if even else "ink", hollow=not even, r=2.8)
        c.label(p, str(F[n]), pos="right", size="footnotesize", gap=4.5)
        c.label(p, rf"F_{{{n}}}", pos="below", size="scriptsize", color="muted", gap=4)
