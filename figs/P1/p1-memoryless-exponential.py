"""P1, Chapter 6, fig:cl-memoryless. The exponential law has no memory.

Panel (a): the density e^{-t} of Exp(1), with the part over t > s = 1 shaded darker. Panel (b): that part moved 1 to
the left and divided by P(T > 1) = e^{-1}; it coincides with the whole density, drawn as a dashed outline. The program
checks the identity e^{-(t + s)} / e^{-s} = e^{-t} on a grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

S = 1.0
TS = np.linspace(0, 4, 401)
assert all(abs(math.exp(-(t + S)) / math.exp(-S) - math.exp(-t)) < 1e-12 for t in TS)

ALT = ("Two panels. (a) The decaying density e to the minus t, with the region to the right of t = 1 shaded. (b) The "
       "shaded region moved left to start at 0 and stretched upward; it fills exactly the dashed outline of the "
       "original density.")


@figure("p1-memoryless-exponential", size=(FULL, 1.9), panels=2, share=True, aspect="auto", alt=ALT)
def memoryless(a, b):
    xs = np.linspace(S, 5, 120)
    a.region([(S, 0)] + [(x, math.exp(-x)) for x in xs] + [(5, 0)], k=0.45)
    a.function(lambda t: math.exp(-t), 0, 5, color="accent", width=style.CURVE)
    a.segment((S, 0), (S, math.exp(-S)), color="muted", width=style.CONSTR, dash="dashed")
    a.axes(0, 5, 0, 1.1, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], xticklabels=["s", "2", "3", "4"],
           yticks=[1], zero="0")
    a.caption = r"$e^{-t}$, and the part where $T > s$"
    xs = np.linspace(0, 4, 120)
    b.region([(0, 0)] + [(x, math.exp(-(x + S)) / math.exp(-S)) for x in xs] + [(4, 0)], k=0.45)
    b.function(lambda t: math.exp(-t), 0, 5, color="ink", width=style.VECTOR, dash="dashed")
    b.axes(0, 5, 0, 1.1, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[1], zero="0")
    b.caption = r"moved by $s$, divided by $e^{-s}$"
