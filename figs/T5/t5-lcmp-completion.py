"""T5, Chapter 2, fig:lcmp-completion. The levels of the 5-adic valuation in Q and in Q_5, with the four unit classes.

The program checks that the four sample elements c, c + 5, c - 5, c + 25, times 5^v, are in the box (v, c).
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

LEVELS, CLASSES = [2, 1, 0, -1], [1, 2, 3, 4]


def level_and_class(x):
    v = 0
    while x.numerator % 5 == 0:
        x, v = x / 5, v + 1
    while x.denominator % 5 == 0:
        x, v = x * 5, v - 1
    return v, x.numerator * pow(x.denominator, -1, 5) % 5


for lev in LEVELS:
    for cl in CLASSES:
        samples = [F(u) * F(5) ** lev for u in (cl, cl + 5, cl - 5, cl + 25)]
        assert len(set(samples)) == 4 and all(level_and_class(x) == (lev, cl) for x in samples)

ALT = ("Two tables with the same rows v = 2, 1, 0, -1 and the same four columns for the classes 1, 2, 3, 4 of units "
       "modulo 5. In the left table, for Q, each box holds four dots. In the right table, for Q_5, each box is full.")


@figure("t5-lcmp-completion", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.9, 11.3, -5.35, 0.95)
    for x0, full in ((0, False), (6.4, True)):
        for j, cl in enumerate(CLASSES):
            c.label((x0 + 1.15 * j + 0.5, 0.45), str(cl), pos="center", size="footnotesize", color="muted", gap=0)
        for i, lev in enumerate(LEVELS):
            y = -1.1 * i - 0.95
            if x0 == 0:
                c.label((-0.35, y + 0.42), f"v = {lev}", pos="left", size="footnotesize", gap=0)
            for j in range(4):
                x = x0 + 1.15 * j
                c.rounded_rect(x, y, x + 1.0, y + 0.85, 0.1, color="accent", width=0.8,
                               fill=tint("accent", 0.55) if full else None)
                if not full:
                    for dx, dy in ((0.22, 0.27), (0.45, 0.6), (0.62, 0.3), (0.82, 0.58)):
                        c.point((x + dx, y + dy), r=1.2, color="accent")
        c.label((x0 + 2.2, -4.62), r"\vdots", pos="center", size="footnotesize", color="muted", gap=0)
    c.text((2.2, -5.1), r"(a) $\mathbb{Q}$", size="footnotesize", gap=0)
    c.text((8.6, -5.1), r"(b) $\mathbb{Q}_5$", size="footnotesize", gap=0)
