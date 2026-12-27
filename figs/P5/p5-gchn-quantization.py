"""P5, Chapter 10, fig:gchn-quantization. A density on [10, 30] with cells of the width 2 and the law of the rounded value.

The density is (3/40)(1 - (x - 20)^2/100). A bar on the right is the area of one cell. The program checks that the
areas have the sum 1 and that each one is the width 2 times a height that the density takes near the middle of the cell.
"""

from mhb.figlib import FULL, figure, tint

WIDTH = 2


def f(x):
    return 0.075 * (1 - ((x - 20) / 10) ** 2)


def below(x):
    u = (x - 20) / 10
    return 0.75 * (u - u ** 3 / 3)


CELLS = list(range(10, 30, WIDTH))
AREA = [below(a + WIDTH) - below(a) for a in CELLS]
assert abs(sum(AREA) - 1) < 1e-12
assert all(abs(p - WIDTH * f(a + 1)) < 6e-4 for a, p in zip(CELLS, AREA))

ALT = ("Two panels with the same axes, from 10 to 30 across and from 0 to 0.15 upwards. Left: a density in the form of a "
       "flat arch with its top 0.075 at 20. Thin vertical lines cut the area below it into ten cells of the width 2, and "
       "one cell is shaded. Right: ten bars, one for each cell, with the same arch form and heights up to 0.15, twice as "
       "high as the density.")


@figure("p5-gchn-quantization", size=(FULL, 1.9), panels=2, aspect="auto", alt=ALT)
def quantization(a, b):
    xs = [10 + i / 10 for i in range(201)]
    a.region([(16 + i / 10, 100 * f(16 + i / 10)) for i in range(21)] + [(18, 0), (16, 0)], color="accent", k=0.45)
    for x in CELLS[1:]:
        a.segment((x, 0), (x, 100 * f(x)), color="muted", width=0.5)
    for x, p in zip(CELLS, AREA):
        b.polygon([(x + 0.25, 0), (x + 1.75, 0), (x + 1.75, 100 * p), (x + 0.25, 100 * p)],
                  fill=tint("accent", 0.45 if x == 16 else 0.8), color="accent", width=0.6)
    for c in (a, b):
        c.axes(10, 30, 0, 15, xlabel="", ylabel="", xticks=[10, 15, 20, 25, 30], yticks=[5, 10, 15],
               yticklabels=["0.05", "0.1", "0.15"], origin=(10, 0), over=1.2, zero="")
    a.curve([(x, 100 * f(x)) for x in xs], color="accent")
    a.label((24.5, 100 * f(24.5)), "f", pos="above right", color="accent")
    a.caption = "the density"
    b.caption = r"the rounded value, $\Delta = 2$"
