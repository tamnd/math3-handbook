"""T2, Chapter 10, fig:dzet-finite-sum. The terms a chi(a) for the quadratic character modulo 23.

The program checks that the squares modulo 23 add up to 92, the other numbers to 161, and that the difference is 3 * 23.
"""

from mhb.figlib import figure

SQUARES = {x * x % 23 for x in range(1, 23)}
TERMS = [(a, a if a in SQUARES else -a) for a in range(1, 23)]
UP, DOWN = sum(t for _, t in TERMS if t > 0), -sum(t for _, t in TERMS if t < 0)
assert (UP, DOWN) == (92, 161) and DOWN - UP == 3 * 23

ALT = ("22 bars. The bars for the eleven squares " + ", ".join(str(a) for a in sorted(SQUARES)) + " go up from the axis, and "
       "the other eleven go down. The length of each bar is its number, so the bars grow from left to right.")


@figure("t2-dzet-finite-sum", size=(4.8, 2.6), alt=ALT, aspect="auto")
def plot(c):
    c.view(-1.3, 27, -25, 23)
    c.segment((0, 0), (23, 0), color="ink", width=0.5)
    c.segment((0, -23), (0, 20), color="ink", width=0.5)
    for y in (-20, -10, 10, 20):
        c.tick((0, y), (1, 0))
        c.label((0, y), str(y), pos="left", size="footnotesize")
    for a, t in TERMS:
        c.polygon([(a - 0.33, 0), (a + 0.33, 0), (a + 0.33, t), (a - 0.33, t)],
                  fill="series1!35" if t > 0 else "series2!35", color="series1" if t > 0 else "series2", width=0.6)
        c.label((a, 0), str(a), pos="below" if t > 0 else "above", size="scriptsize", gap=1.5)
    c.label((23, 10), "+92", pos="right", color="series1", size="footnotesize")
    c.label((23, -12), "-161", pos="right", color="series2", size="footnotesize")
