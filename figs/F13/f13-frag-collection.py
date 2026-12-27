"""F13, Chapter 8, fig:frag-collection. Seven numbers, one witness for each, and one bound for all witnesses.
"""

from mhb.figlib import FULL, figure

WITNESS = [2, 6, 1, 9, 4, 7, 3]
BOUND = max(WITNESS)
assert (len(WITNESS), BOUND) == (7, 9)

HI = 2.2
ALT = ("A diagram with the numbers x from 0 to 6 on the horizontal axis and y on the vertical axis. Above each x stands one point. The heights "
       "of the seven points are 2, 6, 1, 9, 4, 7 and 3. A thin line joins each point to the axis. A thick dashed horizontal line with the "
       "label w is 9 runs through the highest point, and all other points are below it.")


@figure("f13-frag-collection", size=(FULL, HI), alt=ALT)
def collection(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, y0, dx, dy = 1.6, 0.6, 1.45, 0.45
    c.arrow((x0 - 0.7, y0), (x0 + 6.8 * dx, y0), width=0.6, color="muted")
    c.arrow((x0 - 0.7, y0), (x0 - 0.7, H - 0.02), width=0.6, color="muted")
    c.label((x0 + 6.8 * dx + 0.2, y0), "x", pos="center", size="small", color="muted")
    c.label((x0 - 1.0, H - 0.2), "y", pos="center", size="small", color="muted")
    for y in (3, 6, 9):
        c.tick((x0 - 0.7, y0 + y * dy), (1, 0), color="muted")
        c.label((x0 - 1.0, y0 + y * dy), str(y), pos="center", size="footnotesize", color="muted")
    top = y0 + BOUND * dy
    c.segment((x0 - 0.7, top), (x0 + 6.5 * dx, top), width=1.3, color="accent", dash="dashed")
    c.label((x0 + 6.5 * dx + 0.1, top), "w = 9", pos="right", size="small", color="accent", gap=0)
    for x, y in enumerate(WITNESS):
        p = (x0 + x * dx, y0 + y * dy)
        c.segment((p[0], y0), p, width=0.6, color="muted")
        c.point(p, r=2.2)
        c.label((p[0], y0 - 0.3), str(x), pos="center", size="footnotesize", color="muted")
