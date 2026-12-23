"""T5, Chapter 4, fig:lcdv-powers. The eight square classes of Q_2 by the level of the unit and the parity of the order.

The program checks modulo 2^10 that the odd squares are the numbers 1 modulo 8, and computes the levels.
"""

from mhb.figlib import FULL, figure, tint

SQUARES = {x * x % 1024 for x in range(1, 1024, 2)}
assert SQUARES == {u for u in range(1024) if u % 8 == 1}


def level(u):
    return next((n for n in (1, 2) if (u - 1) % 2 ** (n + 1)), 3)


COLUMNS = [[u for u in (1, 3, 5, 7) if level(u) == n] for n in (1, 2, 3)]
assert COLUMNS == [[3, 7], [5], [1]]

ALT = ("A table with two rows and three columns. The columns are level 1, level 2 and level at least 3. For even "
       "valuation the classes are 3 and 7, then 5, then 1. For odd valuation they are 6 and 14, then 10, then 2. The "
       "cell of the class 1 is filled.")


@figure("t5-lcdv-powers", size=(FULL * 0.9, 1.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.0, 9.3, -2.3, 1.0)
    edges = [0.0, 4.4, 6.7, 9.0]
    for r, factor in enumerate((1, 2)):
        for i, col in enumerate(COLUMNS):
            x0, x1 = edges[i], edges[i + 1]
            c.polygon([(x0, -r - 1), (x1, -r - 1), (x1, -r), (x0, -r)], color="muted", width=0.6,
                      fill=tint("accent", 0.7) if (r, i) == (0, 2) else None)
            for j, u in enumerate(col):
                x = x0 + (x1 - x0) * (j + 0.5) / len(col)
                c.label((x, -r - 0.5), str(factor * u), pos="center", size="small")
        c.label((-0.25, -r - 0.5), ("v" + r"\text{ even}", "v" + r"\text{ odd}")[r], pos="left", size="footnotesize")
    for i, name in enumerate((r"\text{level }1", r"\text{level }2", r"\text{level} \geq 3")):
        c.label(((edges[i] + edges[i + 1]) / 2, 0.45), name, pos="center", size="footnotesize", color="muted")
