"""G4, Chapter 1, fig:smf-cube-root.

The two charts phi(x) = x and psi(x) = x^3 of the real line, and their transition maps. (a) The graph of
psi o phi^{-1}(t) = t^3, smooth. (b) The graph of phi o psi^{-1}(t) = t^{1/3}, which has a vertical tangent at 0, so
it is not differentiable there and the two charts are not smoothly compatible.

The program checks that the difference quotient of t^{1/3} at 0 is h^{-2/3}, which grows without bound, and that the
two maps are inverse to each other.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def cbrt(t):
    return math.copysign(abs(t) ** (1 / 3), t)


for t in np.linspace(-2, 2, 81):
    assert abs(cbrt(t ** 3) - t) < 1e-12 and abs(cbrt(t) ** 3 - t) < 1e-12
for h in (1e-2, 1e-4, 1e-6):
    assert abs(cbrt(h) / h - h ** (-2 / 3)) < 1e-6 * h ** (-2 / 3)
assert cbrt(1e-6) / 1e-6 > 9999

ALT = ("Two graphs side by side. On the left the cube t cubed, flat at the origin, labelled psi composed with phi "
       "inverse. On the right the cube root of t, which rises steeply through the origin with a vertical tangent "
       "there, along the vertical axis, labelled phi composed with psi inverse.")


@figure("g4-smf-cube-root", size=(FULL, 2.0), panels=2, alt=ALT)
def cube_root(a, b):
    for ax in (a, b):
        ax.axes(-1.6, 1.6, -1.6, 1.6, xlabel="t", ylabel="", xticks=(-1, 1), yticks=(-1, 1))
    a.function(lambda t: t ** 3, -1.17, 1.17, color="series1")
    b.function(cbrt, -1.6, 1.6, n=400, color="series3")
    a.label((0.15, -1.2), r"\psi\circ\varphi^{-1}(t) = t^3", pos="right", color="series1")
    b.label((0.5, 1.35), r"\varphi\circ\psi^{-1}(t) = t^{1/3}", pos="right", color="series3")
