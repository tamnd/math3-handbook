"""N1, Chapter 6, fig:int-inverse. A strictly increasing continuous function and its inverse.

f(x) = x^2 maps [0, 1.5] onto [0, 2.25] and is strictly increasing there. Its inverse is the square root on [0, 2.25].
The graph of the inverse is the mirror image of the graph of f in the dashed line y = x: the point (a, f(a)) with a =
1.2 goes to (f(a), a). The program checks that the two marked points are mirror images and lie on the two graphs.
"""

import math

from mhb.figlib import WIDE, figure, style

A = 1.2
FA = A * A
assert abs(math.sqrt(FA) - A) < 1e-12 and abs(FA - 1.44) < 1e-12


@figure("n1-monotone-inverse", size=(WIDE, 2.8), aspect="equal", alt="A parabola arc rising from the origin and the square root curve, mirror images of each other in the dashed diagonal; a dotted segment joins a point on one curve to its mirror point on the other.")
def inverse(c):
    c.axes(0, 2.4, 0, 2.4, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[1, 2])
    c.segment((0, 0), (2.35, 2.35), color="muted", width=style.CONSTR, dash="dashed")
    c.function(lambda x: x * x, 0, 1.5, color="accent")
    c.function(math.sqrt, 0, 2.25, n=600, color="ink")
    c.segment((A, FA), (FA, A), color="muted", width=style.CONSTR, dash="dotted")
    c.point((A, FA), color="accent", r=1.6)
    c.point((FA, A), r=1.6)
    c.label((A, FA), r"(a, f(a))", pos="left", size="footnotesize")
    c.label((FA, A), r"(f(a), a)", pos="below right", size="footnotesize")
    c.label((1.5, 2.25), r"y = x^2", pos="left", size="footnotesize")
    c.label((2.25, 1.5), r"y = \sqrt{x}", pos="above", size="footnotesize")
    c.label((2.35, 2.35), r"y = x", pos="right", size="footnotesize")
