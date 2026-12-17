"""A5, Chapter 2, fig:splf-extend. Extending sigma: K -> K' to tau: K(alpha) -> K'(alpha').

A square: K and K' at the bottom joined by sigma, K(alpha) and K'(alpha') at the top joined by tau, and vertical
inclusions. On the sides, alpha is a root of m and alpha' a root of m^sigma. The program checks the example of the
text: sigma the identity of Q, m = x^3 - 2, and three choices of alpha'.
"""

import cmath
import math

from mhb.figlib import figure

T = 2 ** (1 / 3)
CHOICES = [T * cmath.exp(2j * math.pi * k / 3) for k in range(3)]
assert len({round(z.real, 9) + 1j * round(z.imag, 9) for z in CHOICES}) == 3
assert all(abs(z ** 3 - 2) < 1e-12 for z in CHOICES)

ALT = ("A square diagram. Bottom left K, bottom right K prime, joined by an arrow sigma. Top left K of alpha, top "
       "right K prime of alpha prime, joined by a dashed arrow tau. Vertical lines join K to K of alpha and K prime to "
       "K prime of alpha prime. On the left: m of alpha equals 0. On the right: m sigma of alpha prime equals 0.")

H = 0.27


def box(c, x, y, w, t):
    c.rounded_rect(x - w, y - H, x + w, y + H, 0.1, color="ink", width=0.6, fill="white")
    c.label((x, y), t, pos="center")


@figure("a5-splf-extend", size=(4.4, 1.9), alt=ALT)
def square(c):
    xl, xr, yb, yt = 0.0, 3.2, 0.0, 1.6
    c.segment((xl, yb + H), (xl, yt - H), color="ink", width=0.6)
    c.segment((xr, yb + H), (xr, yt - H), color="ink", width=0.6)
    c.arrow((xl + 0.4, yb), (xr - 0.4, yb), color="ink", width=0.6)
    c.label(((xl + xr) / 2, yb), r"\sigma", pos="below", gap=3)
    c.path([(xl + 0.55, yt), (xr - 0.62, yt)], color="accent", width=0.9, dash="dashed", arrow="->")
    c.label(((xl + xr) / 2, yt), r"\tau", pos="above", color="accent", gap=3)
    box(c, xl, yb, 0.3, r"K")
    box(c, xr, yb, 0.3, r"K'")
    box(c, xl, yt, 0.5, r"K(\alpha)")
    box(c, xr, yt, 0.58, r"K'(\alpha')")
    c.label((xl, (yb + yt) / 2), r"m(\alpha) = 0", pos="left", size="footnotesize", gap=4)
    c.label((xr, (yb + yt) / 2), r"m^\sigma(\alpha') = 0", pos="right", size="footnotesize", gap=4)
