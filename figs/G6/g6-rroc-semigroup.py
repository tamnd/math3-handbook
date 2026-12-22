"""G6, Chapter 6, fig:rroc-semigroup. The orders of the poles at infinity on y^2 = x^5 - 1.

The numbers 0 to 10. A number 2i + 5j with j <= 1 occurs as the order of the pole of x^i y^j, and the program checks
that only 1 and 3 do not occur, and that the numbers that occur are closed under addition.
"""

from mhb.figlib import FULL, figure

N = 10
NAME = {}
for j in (0, 1):
    for i in range(6):
        x = "" if i == 0 else "x" if i == 1 else f"x^{i}"
        NAME[2 * i + 5 * j] = (x + ("y" if j else "")) or "1"
ORDERS = [n for n in range(N + 1) if n in NAME]
assert [n for n in range(N + 1) if n not in NAME] == [1, 3]
assert all(a + b in NAME for a in ORDERS for b in ORDERS if a + b <= N)

ALT = ("A line with dots at the numbers 0 to 10. The dots at 1 and 3 are hollow, and the others are filled. Above the "
       "filled dots are the functions 1, x, x squared, y, x cubed, x y, x to the fourth, x squared y and x to the "
       "fifth.")


@figure("g6-rroc-semigroup", size=(FULL * 0.85, 0.85), aspect="auto", alt=ALT)
def plot(c):
    c.arrow((-0.4, 0), (N + 0.8, 0), color="muted", width=0.7)
    for n in range(N + 1):
        c.point((n, 0), r=2.4, color="accent" if n in NAME else "ink", hollow=n not in NAME)
        c.label((n, 0), str(n), pos="below", size="footnotesize", gap=5)
        if n in NAME:
            c.label((n, 0), NAME[n], pos="above", size="footnotesize", gap=5, color="accent")
