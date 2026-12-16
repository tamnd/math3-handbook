"""N5, Chapter 1, fig:hol-principal-arg.

The principal argument jumps on the negative real axis. The points z = -1 + 0.25i and its conjugate lie close to
each other on the two sides of the cut, but Arg z = pi - arctan(1/4) = 2.897 and Arg of the conjugate is -2.897.
The arcs show the two angles, measured from the positive real axis.

The method: the program computes the two principal arguments with cmath.phase and checks them against
pi - arctan(1/4).
"""

import cmath
import math

from mhb.figlib import FULL, figure

ZP = -1 + 0.25j
ZM = ZP.conjugate()
A = math.pi - math.atan(0.25)
assert abs(cmath.phase(ZP) - A) < 1e-12 and abs(cmath.phase(ZM) + A) < 1e-12
assert round(A, 3) == 2.897
ALT = ("The complex plane with the negative real axis drawn as a thick line, the cut. Two points lie just above and "
       "just below the cut at -1 plus or minus 0.25i. An arc runs counterclockwise from the positive real axis to "
       "the upper point, and a second arc runs clockwise to the lower point.")


def arc(r, a):
    return [(r * math.cos(a * k / 60), r * math.sin(a * k / 60)) for k in range(61)]


@figure("n5-hol-principal-arg", size=(FULL * 0.45, 1.9), alt=ALT)
def principal(c):
    c.view(-1.7, 1.3, -0.95, 0.95)
    c.axes(-1.6, 1.2, -0.85, 0.85, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[])
    c.segment((-1.6, 0), (0, 0), color="accent", width=1.8)
    c.path(arc(0.45, A), color="ink", width=0.6, arrow="->")
    c.path(arc(0.3, -A), color="ink", width=0.6, arrow="->", dash="dashed")
    c.point((ZP.real, ZP.imag), label="z", pos="above")
    c.point((ZM.real, ZM.imag), label=r"\bar z", pos="below")
    c.label((0.3, 0.38), r"\operatorname{Arg} z", pos="above right", size="scriptsize")
    c.label((0.22, -0.25), r"\operatorname{Arg} \bar z", pos="below right", size="scriptsize")
