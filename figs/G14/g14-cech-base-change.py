"""G14, Chapter 2, fig:cech-base-change. The square of a base change and the two ways for the cohomology of a sheaf."""

from mhb.figlib import FULL, figure

ALT = ("Left: a square of schemes. The arrow g' goes from X' to X, the arrow g from Y' to Y, the arrow f' from X' down "
       "to Y' and the arrow f from X down to Y. Right: the sheaf F at the upper right corner. One way goes down to the "
       "sheaf R^i f_* F and then left to its pullback by g. The other way goes left to F' and then down to R^i f'_* F'. "
       "At the lower left a colored arrow goes from the first result to the second one.")


@figure("g14-cech-base-change", size=(FULL, 2.0), alt=ALT)
def square(c):
    w, h = 2.6, 2.4
    for (x, y), name in (((0, h), "X'"), ((w, h), "X"), ((0, 0), "Y'"), ((w, 0), "Y")):
        c.label((x, y), name, pos="center")
    e = 0.42
    c.arrow((e, h), (w - e, h))
    c.label((w / 2, h), "g'", pos="above")
    c.arrow((e, 0), (w - e, 0))
    c.label((w / 2, 0), "g", pos="below")
    c.arrow((0, h - e), (0, e))
    c.label((0, h / 2), "f'", pos="left")
    c.arrow((w, h - e), (w, e))
    c.label((w, h / 2), "f", pos="right")
    x, r = 6.3, 4.6
    c.label((x + r, h), r"\mathcal{F}", pos="center")
    c.label((x, h), r"\mathcal{F}' = g'^\ast\mathcal{F}", pos="center")
    c.label((x + r, 0), r"R^if_\ast\mathcal{F}", pos="center")
    c.label((x + 1.75, 0), r"g^\ast R^if_\ast\mathcal{F}", pos="center")
    c.label((x - 0.75, 0), r"R^if'_\ast\mathcal{F}'", pos="center")
    c.arrow((x + r - 0.35, h), (x + 1.15, h))
    c.arrow((x + r, h - e), (x + r, e))
    c.arrow((x + r - 0.75, 0), (x + 2.6, 0))
    c.arrow((x - 0.2, h - e), (x - 0.6, e))
    c.arrow((x + 0.9, 0), (x + 0.0, 0), color="accent", width=1.6)
