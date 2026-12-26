"""C8, Chapter 5, fig:symn-reduced. The effective potential of the spherical pendulum, m = g = l = 1, c = 1.

U_eff(theta) = 1/(2 sin^2 theta) - cos theta. The program asserts that U_eff = 1/2 at 90 degrees and at
arccos((sqrt 17 - 1)/4) = 38.67 degrees, and that U_eff < 1/2 between them and U_eff > 1/2 outside.
"""

import math

import numpy as np
from symnkit import points

from mhb.figlib import figure, style
from mhb.figlib.tikz import tint


def u(d):
    t = math.radians(d)
    return 1 / (2 * math.sin(t) ** 2) - math.cos(t)


D1 = math.degrees(math.acos((math.sqrt(17) - 1) / 4))
assert abs(D1 - 38.67) < 5e-3 and abs(u(D1) - 0.5) < 1e-12 and abs(u(90) - 0.5) < 1e-12
for d in np.linspace(5, 175, 341):
    if abs(d - D1) > 1e-6 and abs(d - 90) > 1e-6:
        assert (u(d) < 0.5) == (D1 < d < 90)
DS = [d for d in np.linspace(10, 170, 641) if u(d) <= 3.6]

ALT = ("A curve over the angle from 0 to 180 degrees that is high near both ends and has one valley near 58 degrees. "
       "A dashed level line at one half cuts it at 38.67 and at 90 degrees, and the band between these angles is "
       "shaded.")


@figure("c8-symn-reduced", size=(4.6, 2.5), aspect="auto", alt=ALT)
def reduced(c):
    c.axes(0, 190, -0.4, 3.7, xlabel=r"\theta", ylabel=r"U_{\mathrm{eff}}", xticks=(D1, 90, 180),
           xticklabels=(r"38.67^\circ", r"90^\circ", r"180^\circ"), yticks=(1, 2, 3), zero="")
    c.path([(D1, 0), (90, 0), (90, 3.4), (D1, 3.4)], color=None, closed=True, fill=tint("accent", 0.85))
    c.segment((0, 0.5), (180, 0.5), color="ink", width=style.CONSTR, dash="dashed")
    c.label((180, 0.5), r"E = \tfrac12", pos="above left", gap=2)
    c.curve([(float(d), u(d)) for d in DS])
    for d in (D1, 90):
        c.point((d, 0.5), color="ink", r=2.0)
