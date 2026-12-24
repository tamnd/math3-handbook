"""P8, Chapter 5, fig:lsi-entropy. The entropy of a variable with two values as a gap between a chord and a curve.

The curve is y log y, the values are 0.2 and 2 with probability 1/2 each. The program checks the gap 0.427 at the mean
1.1 against the definition of the entropy.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def f(y):
    return y * math.log(y) if y > 0 else 0.0


A, B = 0.2, 2.0
M = (A + B) / 2
TOP = (f(A) + f(B)) / 2
assert math.isclose(M, 1.1) and math.isclose(TOP - f(M), 0.427, abs_tol=5e-4)
CURVE = [(y, f(y)) for y in np.linspace(0, 2.2, 221)]

ALT = ("The curve y log y from 0 to 2.2, with its least value near 0.37, and a chord between its points at 0.2 and 2. A "
       "thick vertical segment at 1.1 joins the curve to the chord.")


@figure("p8-lsi-entropy", size=(WIDE * 0.9, 2.1), aspect="auto", alt=ALT)
def gap(a):
    a.axes(0, 2.35, -0.5, 1.85, xlabel="y", ylabel="", xticks=[0.2, 1.1, 2], xticklabels=["0.2", "1.1", "2"],
           yticks=[1], origin=(0, 0), over=0.02)
    a.segment((A, f(A)), (B, f(B)), color="ink", width=0.9)
    a.curve(CURVE, color="accent", width=1.2)
    a.segment((M, f(M)), (M, TOP), color="ink", width=2.0)
    a.point((A, f(A)), r=1.6)
    a.point((B, f(B)), r=1.6)
    a.label((M, (f(M) + TOP) / 2 + 0.12), r"\operatorname{Ent}(Y)", pos="above left", gap=6)
    a.label((1.72, f(1.72)), r"y \log y", pos="below right", color="accent")
