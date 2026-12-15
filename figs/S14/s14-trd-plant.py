"""S14, Chapter 9, fig:trd-plant. The heights of a bean plant on the days 2 to 12, the trend line
y = 3/2 x + 1 of two groups, and the estimates for day 7 (11.5 cm) and day 14 (22 cm)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane

DATA = [(2, 5), (4, 6), (6, 10), (8, 14), (10, 15), (12, 19)]
BOX = (0, 16, 0, 26)
M, B = Fraction(3, 2), 1


@figure("s14-trd-plant", size=(FULL * 0.65, 2.9), alt="A coordinate plane with the day across, from 0 to 16, and the height in cm up, from 0 to 26. Six dots for the days 2 to 12 rise from height 5 to height 19. The trend line y = 3/2 x + 1 passes among them. A hollow dot on the line at day 7 marks the estimate 11.5, between the data. A hollow dot on the line at day 14 marks the estimate 22, to the right of the data.")
def plant(c):
    left, right = DATA[:3], DATA[3:]
    A = (Fraction(sum(x for x, _ in left), 3), Fraction(sum(y for _, y in left), 3))
    Bp = (Fraction(sum(x for x, _ in right), 3), Fraction(sum(y for _, y in right), 3))
    assert A == (4, 7) and Bp == (10, 16) and (Bp[1] - A[1]) / (Bp[0] - A[0]) == M and A[1] == M * A[0] + B
    P = plane(c, *BOX, ux=0.17, uy=0.1, xstep=2, ystep=2, xevery=1, yevery=2, names=("day", "height (cm)"))
    line(c, P, M, B, BOX, label="y = \\tfrac{3}{2}x + 1", at=15, pos="right")
    for p in DATA:
        dot(c, P, p, color="ink")
    for x, text, pos in ((7, "(7, 11.5)", "above left"), (14, "(14, 22)", "below right")):
        dot(c, P, (x, M * x + B), label=text, pos=pos, hollow=True, r=3.0, check=(M, B))
