"""S15, Chapter 1, fig:exp-ladder.

The powers 2^n for n = -3 to 4 at equal steps on a line, with the power above each place and its value below.
Arrows above the line multiply by 2 (to the right) and arrows below divide by 2 (to the left). The place of 2^0 = 1
is the accent.
"""
from fractions import Fraction

from mhb.figlib import FULL, figure, style

NS = list(range(-3, 5))
VALS = [Fraction(2) ** n for n in NS]
assert VALS[0] == Fraction(1, 8) and VALS[3] == 1 and VALS[-1] == 16
assert all(VALS[k + 1] == 2 * VALS[k] for k in range(len(VALS) - 1))
S = 1.0


def show(v):
    return str(v.numerator) if v.denominator == 1 else rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}"


@figure("s15-exp-ladder", size=(FULL, 1.6), alt="Eight places on a line, from 2 to the -3 on the left to 2 to the 4 on the right, with the values 1/8, 1/4, 1/2, 1, 2, 4, 8 and 16 under them. Curved arrows above go to the right with times 2; arrows below go to the left with divided by 2.")
def ladder(c):
    x0, x1 = 0, (len(NS) - 1) * S
    c.segment((x0 - 0.3, 0), (x1 + 0.3, 0), color="ink", width=style.AXIS)
    for k, (n, v) in enumerate(zip(NS, VALS)):
        x = k * S
        col = "accent" if n == 0 else "ink"
        c.point((x, 0), color=col, r=2.2 if n == 0 else 1.7)
        c.label((x, 0.05), f"2^{{{n}}}", pos="above", color=col, gap=4)
        c.label((x, -0.05), show(v), pos="below", color=col, gap=4)
    for k in range(len(NS) - 1):
        x = k * S
        up = [(x + 0.18 + t * (S - 0.36), 0.32 + 0.22 * (1 - (2 * t - 1) ** 2)) for t in [i / 20 for i in range(21)]]
        down = [(x + S - 0.18 - t * (S - 0.36), -0.32 - 0.22 * (1 - (2 * t - 1) ** 2)) for t in [i / 20 for i in range(21)]]
        c.path(up, color="muted", width=style.CONSTR, arrow="->")
        c.path(down, color="muted", width=style.CONSTR, arrow="->")
        c.label((x + S / 2, 0.54), r"\times 2", pos="above", color="muted", size="scriptsize", gap=1)
        c.label((x + S / 2, -0.54), r"\div 2", pos="below", color="muted", size="scriptsize", gap=1)
