"""N7, Chapter 11, fig:gelf-characters. The characters of C[0, 1] as a copy of [0, 1] in the dual.

Left: the functions u_1(s) = s and u_2(s) = s^2 on K = [0, 1], with a point s = 0.6 and the values of u_1 and u_2
there. Right: each functional phi on C[0, 1] is drawn as the point (phi(u_1), phi(u_2)). The characters delta_s give
the arc (s, s^2); the integral u -> int_0^1 u ds gives the point (1/2, 1/3), which is off the arc. The program
computes the two integrals by the trapezoid rule and checks that (1/2, 1/3) is not on the arc.
"""

import numpy as np

from mhb.figlib import FULL, figure

S0 = 0.6
_x = np.linspace(0, 1, 20001)
_w = np.full(_x.size, 1 / 20000)
_w[0] = _w[-1] = 0.5 / 20000
I1, I2 = float(_w @ _x), float(_w @ _x ** 2)
assert abs(I1 - 0.5) < 1e-12 and abs(I2 - 1 / 3) < 1e-8
assert abs(I1 ** 2 - I2) > 0.08

ALT = ("Two panels. Left: on the interval from 0 to 1, the line u_1(s) = s and the parabola u_2(s) = s^2, with a "
       "dashed vertical line at s = 0.6 meeting them at 0.6 and 0.36. Right: a plane whose axes are the values at "
       "u_1 and u_2. The arc of the points (s, s^2) for s from 0 to 1 is drawn, with the point delta_s at "
       "(0.6, 0.36) on it, and a hollow point at (1/2, 1/3) above the arc, for the integral.")


@figure("n7-gelf-characters", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def characters(left, right):
    left.axes(0, 1, 0, 1, xlabel="s", ylabel="", xticks=[S0, 1], xticklabels=["s", "1"], yticks=[1], over=0.12)
    left.function(lambda s: s, 0, 1, color="ink", width=0.9)
    left.function(lambda s: s * s, 0, 1, color="muted", width=0.9)
    left.helper((S0, 0), (S0, S0))
    left.point((S0, S0), r=1.4, color="ink")
    left.point((S0, S0 * S0), r=1.4, color="muted")
    left.label((0.9, 0.9), "u_1", pos="above left", size="scriptsize")
    left.label((0.9, 0.81), "u_2", pos="below right", size="scriptsize", color="muted")
    left.caption = r"$K = [0, 1]$"
    right.axes(0, 1, 0, 1, xlabel=r"\varphi(u_1)", ylabel=r"\varphi(u_2)", xticks=[0.5, 1],
               xticklabels=[r"\frac12", "1"], yticks=[1 / 3, 1], yticklabels=[r"\frac13", "1"], over=0.12)
    right.curve([(s, s * s) for s in np.linspace(0, 1, 201)], color="series1")
    right.point((S0, S0 * S0), r"\delta_s", pos="below right", color="series1")
    right.point((I1, I2), r=1.8, color="series2", hollow=True)
    right.helper((I1, 0), (I1, I2))
    right.helper((0, I2), (I1, I2))
    right.caption = r"$\varphi \mapsto (\varphi(u_1), \varphi(u_2))$"
