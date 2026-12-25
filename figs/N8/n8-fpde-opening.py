"""N8, Chapter 12, fig:fpde-opening. The Laplacian by the direct way and by the transform.

A square: u goes to Delta u above, hat u goes to -4 pi^2 |xi|^2 hat u below, and the transform and its inverse are the
sides. The program checks the square on the line for u = e^(-pi x^2) at some points: u'' from the inverse transform
of -4 pi^2 xi^2 e^(-pi xi^2) agrees with (4 pi^2 x^2 - 2 pi) e^(-pi x^2).
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def by_transform(x, h=0.01):
    return sum(-4 * PI ** 2 * (k * h) ** 2 * math.exp(-PI * (k * h) ** 2) * math.cos(2 * PI * k * h * x)
               for k in range(-700, 701)) * h


for x in (0.0, 0.3, 1.0):
    assert abs(by_transform(x) - (4 * PI ** 2 * x * x - 2 * PI) * math.exp(-PI * x * x)) < 1e-10

W, H = 4.2, 1.5
G = 0.35

ALT = ("A square of four arrows. Above, an arrow goes from u directly to the Laplacian of u. On the left an arrow "
       "goes down from u to its transform, below an arrow for the multiplication by minus 4 pi squared times the "
       "square of the length of xi goes to the right, and on the right an arrow for the inverse transform goes up "
       "to the Laplacian of u.")


@figure("n8-fpde-opening", size=(FULL * 0.7, 1.8), aspect="equal", alt=ALT)
def opening(c):
    c.label((0, H), "u", pos="center")
    c.label((W, H), r"\Delta u", pos="center")
    c.label((0, 0), r"\hat u", pos="center")
    c.label((W, 0), r"-4\pi^2 |\xi|^2 \, \hat u", pos="center")
    c.arrow((G, H), (W - G, H), color="ink", width=0.8)
    c.label((W / 2, H), r"\Delta", pos="above", size="footnotesize")
    for p, q in (((0, H - G), (0, G)), ((G, 0), (W - 0.85, 0)), ((W, G), (W, H - G))):
        c.arrow(p, q, color="accent", width=0.9)
    c.label((0, H / 2), r"\mathcal{F}", pos="left", size="footnotesize", color="accent")
    c.label((W, H / 2), r"\mathcal{F}^{-1}", pos="right", size="footnotesize", color="accent")
    c.label(((G + W - 0.85) / 2, 0), r"\times \, (-4\pi^2 |\xi|^2)", pos="above", size="footnotesize", color="accent")
