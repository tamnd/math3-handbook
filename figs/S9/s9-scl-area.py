"""S9, Chapter 10, fig:scl-area. A square of side 1 and its copies with the scale factors 2 and 3: 1, 4 and 9 small
squares."""

from mhb.figlib import FULL, figure, tint


def square(c, x0, k):
    c.polygon([(x0, 0), (x0 + k, 0), (x0 + k, k), (x0, k)], fill=tint("accent", 0.7), color="ink", width=0.9)
    for i in range(1, k):
        c.path([(x0 + i, 0), (x0 + i, k)], color="ink", width=0.4)
        c.path([(x0, i), (x0 + k, i)], color="ink", width=0.4)
    c.label((x0 + k / 2, 0), str(k), pos="below", size="small", gap=3)
    c.label((x0, k / 2), str(k), pos="left", size="small", gap=3)
    c.label((x0 + k / 2, k), f"{k} \\times {k} = {k * k}", pos="above", size="small", gap=4)


@figure("s9-scl-area", size=(FULL, 1.8), alt="Three squares. A square of side 1 holds 1 small square. A square of side 2 holds 4 small squares. A square of side 3 holds 9 small squares.")
def area(c):
    square(c, 0, 1)
    square(c, 3, 2)
    square(c, 7, 3)
    c.text((2, 0.5), "$\\times 2$", pos="center", size="small", color="accent")
    c.text((5.9, 0.5), "$\\times 3$", pos="center", size="small", color="accent")
