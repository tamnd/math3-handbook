"""S9, Chapter 5, fig:dnl-strategies. Three ways to move on a double number line, for 8 minutes of a tap that gives
12 litres. Top: halve, so 4 min and 6 L. Middle: go to one, so 1 min and 1.5 L. Bottom: add pieces, 5 min = 4 min +
1 min, so 7.5 L. The three line pairs are on one canvas, one under the other, each with its name on the right."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import double_line, hop

F = Fraction
L = 9.0
ROWS = [
    ([0, 4, 8], [0, 6, 12], (1,), (2, 1, r"\div 2"), "halve"),
    ([0, 1, 8], [0, F(3, 2), 12], (1,), (2, 1, r"\div 8"), "go to one"),
    ([0, 1, 4, 5, 8], [0, F(3, 2), 6, F(15, 2), 12], (3,), None, "add 4 min and 1 min"),
]


@figure("s9-dnl-strategies", size=(FULL, 3.4), alt="Three double number lines of minutes and litres. The first halves 8 min and 12 L to 4 min and 6 L. The second goes to 1 min and 1.5 L. The third adds 4 min and 1 min to get 5 min and 7.5 L.")
def strategies(c):
    for k, (top, bottom, marked, move, name) in enumerate(ROWS):
        y = -2.9 * k
        xs = double_line(c, top, bottom, length=L, y=y, top_end=8, names=("min", "L"), marked=marked, gap=1.1)
        if move:
            i, j, t = move
            hop(c, xs[i], xs[j], y + 0.55 + 0.5, t, up=True, rise=0.4)
        c.text((L + 0.8, y), name, pos="right", size="normalsize")
    assert F(6) + F(3, 2) == F(15, 2)
