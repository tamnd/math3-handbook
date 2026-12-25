"""C8, Chapter 10, fig:larn-pendulum-action. The action of the pendulum against its energy.

I(E) = (1/2 pi) times the area of one closed level curve of p^2/2 - cos q = E, by the midpoint rule. The program
asserts I(1) = 8/pi = 2.546479 from the left and 4/pi = 1.273240 from the right, and I(E) = (E + 1) + O((E + 1)^2) near
the equilibrium.
"""

import math

import numpy as np
from larnkit import pendulum_action

from mhb.figlib import figure, style

TOP, LOW = 8 / math.pi, 4 / math.pi
assert abs(TOP - 2.546479) < 5e-7 and abs(LOW - 1.273240) < 5e-7
assert abs(pendulum_action(1.0, 4000) - TOP) < 1e-5 and abs(pendulum_action(1 + 1e-10, 20000) - LOW) < 1e-7
assert abs(pendulum_action(-0.999) - 1e-3) < 1e-6
UP = [(1 - u * u, pendulum_action(1 - u * u, 2000)) for u in np.linspace(math.sqrt(2) - 1e-9, 0, 161)]
OUT = [(1 + u * u, pendulum_action(1 + u * u, 4000)) for u in np.linspace(0.004, math.sqrt(1.5), 121)]

ALT = ("The action I over the energy E. A solid curve rises from the point E = -1, I = 0, nearly straight at first, "
       "and ends with a vertical tangent at E = 1 at the height 8 over pi. A dashed curve starts at E = 1 at half this "
       "height and rises to the right.")


@figure("c8-larn-pendulum-action", size=(4.5, 2.5), aspect="auto", alt=ALT)
def action(c):
    c.axes(-1.15, 2.7, 0, 2.9, xlabel="E", ylabel="I", xticks=(-1, 1, 2), yticks=(LOW, TOP),
           yticklabels=(r"4/\pi", r"8/\pi"), zero="0", origin=(-1.15, 0))
    c.segment((1, 0), (1, TOP), color="muted", width=style.CTRL, dash="dashed")
    c.segment((-1.15, TOP), (1, TOP), color="muted", width=style.CTRL, dash="dashed")
    c.segment((-1.15, LOW), (1, LOW), color="muted", width=style.CTRL, dash="dashed")
    c.path(UP, color="accent", width=style.CURVE)
    c.path([(1, LOW)] + OUT, color="accent", width=style.CURVE, dash="dashed")
    c.point((1, TOP), color="accent", r=1.9)
    c.point((1, LOW), color="accent", r=1.9)
