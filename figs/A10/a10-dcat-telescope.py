"""A10, Chapter 12, fig:dcat-telescope. The truncations of a complex and their resolutions."""

from mhb.figlib import FULL, figure

ALT = ("Four columns. In the lower row are bars for the truncations of X at 0, 1 and 2 and for X. Each bar begins at the "
       "left with a dotted end, and it is one degree longer than the bar before. The bar of X has dotted ends on both "
       "sides. Arrows i lead from each one to the next. In the upper row are P_0, P_1, P_2 and P, with arrows j_0 and j_1. "
       "Colored arrows go down from each resolution to its truncation.")
W, STEP, H = 1.2, 0.35, 0.16
X0 = (0.0, 3.2, 6.6, 10.9)
NAMES = (r"\tau^{\le 0}X", r"\tau^{\le 1}X", r"\tau^{\le 2}X", "X")


@figure("a10-dcat-telescope", size=(FULL, 2.2), alt=ALT)
def telescope(c):
    for k, x in enumerate(X0):
        end = x + W + STEP * min(k, 3)
        c.region([(x, -H), (end, -H), (end, H), (x, H)], color="accent" if k == 3 else "muted", k=0.7)
        c.segment((x - 0.4, 0), (x, 0), color="ink", dash="dotted", width=1.2)
        if k == 3:
            c.segment((end, 0), (end + 0.4, 0), color="ink", dash="dotted", width=1.2)
        for i in range(k + 1):
            c.segment((x + W + STEP * i, -H), (x + W + STEP * i, H), color="ink", width=0.7)
        mid = (x + end) / 2
        c.label((mid, -0.3), NAMES[k], pos="below", size="small")
        c.label((mid, 1.9), "P" if k == 3 else f"P_{k}", pos="center", color="accent" if k == 3 else "ink")
        c.arrow((mid, 1.6), (mid, 0.32), color="accent", width=1.0)
        if k < 2:
            nxt = X0[k + 1] + (W + STEP * (k + 1)) / 2
            c.arrow((end + 0.2, 0), (X0[k + 1] - 0.55, 0), width=0.9)
            c.label(((end + X0[k + 1] - 0.35) / 2, 0.05), f"i_{k}", pos="above", size="small")
            c.arrow((mid + 0.4, 1.9), (nxt - 0.4, 1.9), width=0.9)
            c.label(((mid + nxt) / 2, 1.9), f"j_{k}", pos="above", size="small")
        if k == 2:
            for y in (0, 1.9):
                c.label(((end + X0[3] - 0.35) / 2, y), r"\cdots", pos="center")
