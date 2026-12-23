"""G8, Chapter 7, fig:svar-diameters.

For five Einstein metrics with Ric = lam g in the dimension n: the bound pi sqrt((n - 1)/lam) and the diameter. The program checks the
numbers 5.4414, 4.4429, 4.9673, 2.2214 and 1.5708 of the text. For S^n and RP^n the bound does not depend on n; n = 3 is used here.
"""

import math

from mhb.figlib import figure

PI = math.pi
ROWS = (("S^n", 3, 2, PI), (r"\mathbb{R}P^n", 3, 2, PI / 2), (r"S^2 \times S^2", 4, 1, PI * math.sqrt(2)),
        (r"S^3 \times S^3", 6, 2, PI * math.sqrt(2)), (r"\mathbb{C}P^2", 4, 6, PI / 2))
BOUND = [PI * math.sqrt((n - 1) / lam) for _, n, lam, _ in ROWS]
assert [f"{b:.4f}" for b in BOUND] == ["3.1416", "3.1416", "5.4414", "4.9673", "2.2214"]
assert [f"{d:.4f}" for *_, d in ROWS] == ["3.1416", "1.5708", "4.4429", "4.4429", "1.5708"]
ALT = ("Five rows, one for each space. In the first row the full circle lies inside the open one. In the other rows the full circle "
       "lies to the left of the open circle.")


@figure("g8-svar-diameters", size=(4.8, 2.0), alt=ALT)
def picture(ax):
    step = 0.42
    bottom = -step * 4.7
    for x in range(1, 7):
        ax.path([(x, bottom), (x, 0.25)], color="light", width=0.4)
    for i, ((name, _, _, d), b) in enumerate(zip(ROWS, BOUND)):
        y = -step * i
        ax.label((0, y), name, pos="left", gap=4)
        ax.path([(d, y), (b, y)], color="accent", width=0.9)
        ax.point((b, y), r=3.0, color="accent", hollow=True)
        ax.point((d, y), r=1.7, color="ink")
    ax.path([(0, bottom), (6.2, bottom)], color="ink", width=0.5)
    ax.path([(0, bottom), (0, 0.25)], color="ink", width=0.5)
    for x in range(0, 7):
        ax.path([(x, bottom), (x, bottom - 0.06)], color="ink", width=0.5)
        ax.label((x, bottom - 0.06), str(x), pos="below", size="footnotesize", gap=2)
