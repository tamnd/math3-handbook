"""N7, Chapter 11, fig:gelf-transform. An element of l^1(Z) and the range of its Gelfand transform.

Left: x = e_1 + (1/2) e_{-2}, drawn as stems at n = 1 and n = -2. Right: the curve t -> e^{it} + (1/2) e^{-2it},
0 <= t <= 2 pi, which is sigma(x). Its modulus is |e^{3it} + 1/2| >= 1/2, with equality at three points, so the curve
touches the dashed circle of radius 1/2 and never passes through 0. The program checks the minimum modulus and that
the curve winds once around 0.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

X = {1: 1.0, -2: 0.5}
TS = np.linspace(0, 2 * math.pi, 1201)
Z = [sum(c * cmath.exp(1j * n * t) for n, c in X.items()) for t in TS]
assert abs(min(abs(z) for z in Z) - 0.5) < 1e-5
_turn = sum(cmath.phase(Z[i + 1] / Z[i]) for i in range(len(Z) - 1)) / (2 * math.pi)
assert abs(_turn - 1) < 1e-9

ALT = ("Two panels. Left: a stem plot over n from -3 to 3 with a stem of height 1 at n = 1 and a stem of height 1/2 "
       "at n = -2; the other entries are 0. Right: in the complex plane, a curved triangle with three cusps at "
       "the distance 3/2 from the origin, which goes once around it. Its sides touch the dashed circle of radius 1/2 "
       "at three points. A hollow dot marks the origin, which the curve does not reach.")


@figure("n7-gelf-transform", size=(FULL, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def transform(left, right):
    # the heights are drawn twice as large, so that the stems are clear at one scale with the plane
    left.axes(-3.4, 3.4, 0, 2.2, xlabel="n", ylabel=r"x_n", xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2],
              yticklabels=[r"\frac12", "1"], origin=(0, 0), over=0.3, zero="0")
    for n in range(-3, 4):
        v = X.get(n, 0.0)
        if v:
            left.segment((n, 0), (n, 2 * v), color="series1", width=1.0)
        left.point((n, 2 * v), r=1.5, color="series1")
    left.caption = r"$x = e_1 + \frac12 e_{-2}$"
    right.axes(-1.6, 1.6, -1.6, 1.6, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-1, 1],
               yticks=[-1, 1], over=0.15, zero="", bare=("x1",))
    right.circle((0, 0), 0.5, color="muted", width=0.5, dash="dashed")
    right.curve([(z.real, z.imag) for z in Z], color="series1")
    right.point((0, 0), r=1.6, color="ink", hollow=True)
    right.caption = r"$e^{i t} + \frac12 e^{-2 i t}$"
