"""T3, Chapter 6, fig:anzr-local. The three circles of lem:anzr-local for zeta, with invented zeros.

The program checks how many of the zeros lie in each circle, and that the inner circle reaches to the left of 1."""

from math import hypot

from mhb.figlib import FULL, figure

X0, R = 17 / 16, 0.5
ZEROS = [(0.93, 0.10), (0.90, -0.12), (0.75, 0.25), (0.66, -0.20), (0.50, 0.36)]
DIST = sorted(hypot(x - X0, y) for x, y in ZEROS)
assert [sum(d <= r for d in DIST) for r in (R / 4, R / 2, R)] == [0, 2, 4] and X0 - R / 4 == 15 / 16
ALT = ("Three circles with the same centre s_0, which lies a little to the right of the vertical line sigma = 1. The "
       "largest is solid, the middle one has half its radius and is dashed, and the smallest has a quarter of it and is "
       "dotted. The smallest circle reaches a little to the left of the line. Five crosses mark zeros, all to the left "
       "of the line: two in the dashed circle, two more in the solid one, and one outside.")


@figure("t3-anzr-local", size=(FULL * 0.62, 2.7), aspect="equal", alt=ALT)
def local(c):
    c.axes(0.42, 1.65, -0.56, 0.56, xlabel=r"\sigma", ylabel="", xticks=[0.5, 1], xticklabels=[r"\frac{1}{2}", ""],
           yticks=(), origin=(0.42, -0.56), over=0.04, zero="")
    c.segment((1, -0.56), (1, 0.56), color="muted", width=0.8)
    c.label((1, -0.56), "1", pos="below", size="footnotesize", gap=2.6)
    for r, dash in ((R, "solid"), (R / 2, "dashed"), (R / 4, "dotted")):
        c.circle((X0, 0), r, color="accent", dash=dash, width=1.2)
    c.point((X0, 0), color="ink", r=1.6)
    c.label((X0, 0), "s_0", pos="right", size="footnotesize", gap=3)
    for x, y in ZEROS:
        for d in (-1, 1):
            c.segment((x - 0.014, y - d * 0.014), (x + 0.014, y + d * 0.014), color="ink", width=1.0)
