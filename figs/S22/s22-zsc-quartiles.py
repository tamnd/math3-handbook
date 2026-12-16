"""S22, Chapter 5, fig:zsc-quartiles (04-zsc-percentiles.md).

The quartiles of a normal curve are mu - 0.674 sigma and mu + 0.674 sigma; they cut the area into four parts of 0.25.
Below, the box plot of the curve: the IQR is 1.349 sigma, and the fences of the 1.5 x IQR rule lie at mu +- 2.698 sigma,
with the area 0.0070 outside them.
"""
from mhb.figlib import FULL, figure

from s22_nor_draw import Phi, area_under, phi, scaled
from s22_zsc_draw import zq

SY = 10
Q3 = zq(0.75)
F = Q3 + 1.5 * 2 * Q3
assert abs(Q3 - 0.6745) < 5e-5 and abs(F - 2.698) < 5e-4
assert abs(2 * (1 - Phi(F)) - 0.0070) < 5e-5
YB, H = -1.6, 0.45


@figure("s22-zsc-quartiles", size=(FULL, 2.5), aspect="auto", alt="A normal curve cut by vertical lines at mu minus 0.674 sigma, mu and mu plus 0.674 sigma into four regions, each with the area 0.25. Below the axis is a box plot: the box runs between the two quartiles with a line at mu, and dashed marks show the fences at mu minus and plus 2.698 sigma.")
def quartiles(c):
    c.axes(-3.4, 3.4, 0, 4.2, xlabel="", ylabel="", xticks=[-F, -Q3, 0, Q3, F],
           xticklabels=[r"\mu - 2.698\sigma", r"\mu - 0.674\sigma", r"\mu", r"\mu + 0.674\sigma",
                        r"\mu + 2.698\sigma"], yticks=(), origin=(-3.4, 0), zero="")
    for a, b, k in ((-3.4, -Q3, 0.85), (-Q3, 0, 0.62), (0, Q3, 0.62), (Q3, 3.4, 0.85)):
        area_under(c, phi, a, b, k=k, sy=SY)
    c.function(scaled(phi, SY), -3.4, 3.4, color="accent")
    for z in (-Q3, 0, Q3):
        c.segment((z, 0), (z, SY * phi(z)), color="ink", width=0.5)
    for z in (-1.45, -0.34, 0.34, 1.45):
        c.text((z, 0.55 if abs(z) > 1 else 1.4), "0.25", size="footnotesize")
    c.polygon([(-Q3, YB - H), (Q3, YB - H), (Q3, YB + H), (-Q3, YB + H)], color="ink", width=0.6)
    c.segment((0, YB - H), (0, YB + H), color="ink", width=0.6)
    for s in (-1, 1):
        c.segment((s * Q3, YB), (s * F, YB), color="ink", width=0.6)
        c.segment((s * F, YB - H), (s * F, YB + H), color="ink", width=0.6, dash="dashed")
    c.text((3.4, YB), "fences", pos="right", size="footnotesize")
