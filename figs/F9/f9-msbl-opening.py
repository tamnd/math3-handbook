"""F9, Chapter 10, fig:msbl-opening. A cut into fewer than kappa parts has exactly one part of measure 1."""

from mhb.figlib import FULL, figure, tint

W, H = 5.0, 2.2
CUTS = [0.0, 0.7, 1.6, 3.6, 4.3, W]               # the vertical cuts of kappa
BIG = 2                                           # the part from CUTS[2] to CUTS[3] is the large one
LEVELS = [0.0, 0.5, 1.6, H]                       # the cuts of the large part
AGAIN = 1
assert CUTS == sorted(CUTS) and LEVELS == sorted(LEVELS)

ALT = ("Two panels, each with a rectangle kappa that vertical lines cut into five parts. Left: the third part is the widest "
       "one. It is shaded and has the number 1, and the other four parts have the number 0. Right: the third part is cut "
       "again by two horizontal lines into three parts. The middle one is shaded and has the number 1, and all other "
       "parts have the number 0.")


def frame(c):
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=1.0)
    for x in CUTS[1:-1]:
        c.segment((x, 0), (x, H), color="ink", width=0.8)
    for k in range(5):
        if k != BIG:
            c.label(((CUTS[k] + CUTS[k + 1]) / 2, H / 2), "0", pos="center", size="footnotesize")
    c.label((W, H), r"\kappa", pos="right", size="footnotesize", gap=4)


@figure("f9-msbl-opening", size=(FULL * 0.95, 1.7), panels=2, alt=ALT)
def opening(a, b):
    x0, x1 = CUTS[BIG], CUTS[BIG + 1]
    a.polygon([(x0, 0), (x1, 0), (x1, H), (x0, H)], color=None, width=0, fill=tint("accent", 0.8))
    frame(a)
    a.label(((x0 + x1) / 2, H / 2), "1", pos="center", color="accent")
    y0, y1 = LEVELS[AGAIN], LEVELS[AGAIN + 1]
    b.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, width=0, fill=tint("accent", 0.8))
    frame(b)
    for y in LEVELS[1:-1]:
        b.segment((x0, y), (x1, y), color="ink", width=0.8)
    for k in range(3):
        big = k == AGAIN
        b.label(((x0 + x1) / 2, (LEVELS[k] + LEVELS[k + 1]) / 2), "1" if big else "0", pos="center",
                size="small" if big else "footnotesize", color="accent" if big else "ink")
    a.caption = "a cut into five parts"
    b.caption = "the large part cut again"
