"""N23, Chapter 13, fig:jkbn-ellipse. The ellipses with foci -1 and 1 and half axes (rho +- 1/rho)/2 for three numbers rho.

The program checks that the ellipse of rho = (1 + sqrt 26)/5 = 1.2198 passes through i/5 and that the foci are right.
"""

import math

from mhb.figlib import figure

RHO = (1 + math.sqrt(26)) / 5


def axes_of(rho):
    return (rho + 1 / rho) / 2, (rho - 1 / rho) / 2


assert abs(RHO - 1.2198) < 5e-5 and abs(axes_of(RHO)[1] - 0.2) < 1e-12
assert all(abs(a * a - b * b - 1) < 1e-12 for a, b in map(axes_of, (1.1, RHO, 1.5)))

ALT = ("Three ellipses around the same center, one inside the other, with two dots at minus 1 and 1 as common foci and a line between "
       "the dots. The inner dotted ellipse is thin, the solid one is wider, and the dashed one is the largest. The top and the bottom "
       "of the solid ellipse are marked with crosses at plus and minus i over 5.")


@figure("n23-jkbn-ellipse", size=(4.77, 2.3), aspect="equal", alt=ALT)
def ellipse(c):
    c.axes(-1.3, 1.3, -0.56, 0.56, xlabel="", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-0.4, -0.2, 0, 0.2, 0.4], over=0.05, zero="",
           origin=(-1.3, -0.56))
    for rho, color, dash, w in ((1.1, "series3", "dotted", 1.1), (RHO, "series1", None, 1.4), (1.5, "series2", "dashed", 1.1)):
        a, b = axes_of(rho)
        pts = [(a * math.cos(2 * math.pi * k / 200), b * math.sin(2 * math.pi * k / 200)) for k in range(200)]
        kw = {"dash": dash} if dash else {}
        c.path(pts, closed=True, color=color, width=w, **kw)
    c.segment((-1, 0), (1, 0), color="ink", width=1.0)
    c.points([(-1, 0), (1, 0)], color="ink", r=2.0)
    for s in (-1, 1):
        for q in (-1, 1):
            c.segment((-0.03, s * 0.2 - q * 0.03), (0.03, s * 0.2 + q * 0.03), color="ink", width=1.0)
