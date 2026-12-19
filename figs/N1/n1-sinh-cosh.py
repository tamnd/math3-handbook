"""N1, Chapter 16, fig:elem-sinh-cosh. The hyperbolic sine and cosine, and the hyperbola they trace.

Left: cosh x = (e^x + e^-x)/2 and sinh x = (e^x - e^-x)/2 on [-2.2, 2.2], with e^x/2 dotted; both hyperbolic
functions approach e^x/2 as x grows. Right: the point (cosh t, sinh t) runs along the right branch of the
hyperbola x^2 - y^2 = 1, shown for t = 1 at (1.5431, 1.1752). The method: the program checks
cosh^2 - sinh^2 = 1 on a grid, checks the values at t = 1 and cosh 2 = 3.7622 from the text, and checks
cosh x - e^x/2 = e^-x/2.
"""

import math

from mhb.figlib import FULL, figure, style

for k in range(-30, 31):
    t = k / 10
    assert abs(math.cosh(t) ** 2 - math.sinh(t) ** 2 - 1) < 1e-12
    assert abs(math.cosh(t) - math.exp(t) / 2 - math.exp(-t) / 2) < 1e-12
assert abs(math.cosh(1) - 1.5430806348) < 1e-10 and abs(math.sinh(1) - 1.1752011936) < 1e-10
assert abs(math.cosh(2) - 3.7621956911) < 1e-10
C1, S1 = math.cosh(1), math.sinh(1)

ALT = ("Two panels. Left: the graph of cosh x, a U shape with lowest point (0, 1), and the graph of sinh x, "
       "rising through the origin; for large x both hug the dotted curve e^x/2. Right: the right branch of the "
       "hyperbola x^2 - y^2 = 1 with the point (cosh 1, sinh 1) marked and the asymptotes y = x and y = -x dashed.")


@figure("n1-sinh-cosh", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def sinh_cosh(a, b):
    a.axes(-2.2, 2.2, -3.2, 4.2, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-3, -2, -1, 1, 2, 3, 4],
           yticklabels=["-3", "-2", "-1", "", "2", "3", "4"], zero="")
    a.label((0, 1), "1", pos="below left", size="footnotesize", gap=2.6)
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    a.function(lambda x: math.exp(x) / 2, -2.2, math.log(8.4), color="muted", width=style.CTRL, dash="dotted")
    a.function(math.cosh, -2.06, 2.06, color="accent")
    a.function(math.sinh, -1.87, math.asinh(4.2), color="ink", width=style.VECTOR, dash="dashed")
    a.label((-2.06, math.cosh(2.06)), r"\cosh", pos="right", color="accent", size="footnotesize")
    a.label((1.5, math.sinh(1.5)), r"\sinh", pos="below right", size="footnotesize")
    b.axes(-0.5, 3, -2.5, 2.5, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[-2, -1, 1, 2],
           xticklabels=["", "2"])
    b.label((1, 0), "1", pos="below left", size="footnotesize", gap=2.6)
    for s in (1, -1):
        b.segment((0, 0), (2.5, s * 2.5), color="muted", width=style.CONSTR, dash="dashed")
    b.curve([(math.cosh(k / 50), math.sinh(k / 50)) for k in range(-80, 81)], color="ink", width=style.VECTOR)
    b.segment((0, 0), (C1, S1), color="accent", width=style.CTRL)
    b.point((C1, S1), color="accent", r=1.7)
    b.label((C1, S1), r"(\cosh 1, \sinh 1)", pos="right", color="accent", size="footnotesize")
