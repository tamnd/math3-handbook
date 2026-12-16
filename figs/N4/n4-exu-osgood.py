"""N4, Chapter 3, fig:exu-osgood. The integral of 1/omega near 0 for three moduli.

G(eps) = int_eps^{1/e} dr / omega(r) against x = log10(1/eps). For omega(r) = r, G = log(1/eps) - 1. For
omega(r) = r log(1/r), G = log log(1/eps). For omega(r) = 3 r^(2/3), G = e^(-1/3) - eps^(1/3) < 0.72. The program
checks the closed forms against a numerical integral in the variable u = log(1/r).
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

LN10 = math.log(10)
X0, X1, Y1 = math.log10(math.e), 12.0, 5.0
MODULI = {
    "lin": (lambda r: r, lambda e: math.log(1 / e) - 1),
    "loglog": (lambda r: r * math.log(1 / r), lambda e: math.log(math.log(1 / e))),
    "cube": (lambda r: 3 * r ** (2 / 3), lambda e: math.exp(-1 / 3) - e ** (1 / 3)),
}
for om, g in MODULI.values():
    for x in (1.0, 3.0, 6.0):
        eps = 10.0 ** -x
        us = np.linspace(1.0, math.log(1 / eps), 20001)
        vals = [math.exp(-u) / om(math.exp(-u)) for u in us]
        num = float(np.trapezoid(vals, us))
        assert abs(num - g(eps)) < 1e-6 * max(1.0, g(eps))
assert MODULI["cube"][1](1e-30) < math.exp(-1 / 3) and abs(math.exp(-1 / 3) - 0.72) < 0.005

ALT = ("Three curves against log10(1/epsilon) from 0.43 to 12. A straight line rises fast and leaves the top of the "
       "picture near 2.6. A curve in the accent colour rises slowly and keeps rising, to about 3.3 at 12. A dashed "
       "curve rises to about 0.7 and stays below it.")
H_IN = 2.5


@figure("n4-exu-osgood", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def osgood(c):
    c.view(-0.6, X1 + 1.2, -0.6, Y1 + 0.6)
    c.axes(0, X1, 0, Y1, xlabel=r"\log_{10}(1/\varepsilon)", ylabel="G", xticks=[2, 4, 6, 8, 10, 12],
           yticks=[1, 2, 3, 4, 5])
    xs = np.linspace(X0, X1, 400)
    for key, color, dash, width in (("lin", "ink", "solid", style.VECTOR), ("loglog", "accent", "solid", style.CURVE),
                                    ("cube", "ink", "dashed", style.VECTOR)):
        g = MODULI[key][1]
        pts = [(x, g(10.0 ** -x)) for x in xs if g(10.0 ** -x) <= Y1 + 0.2]
        c.curve(pts, color=color, width=width, dash=dash)
    c.label((2.5, 4.6), r"\omega = r", pos="left", size="footnotesize")
    c.label((X1, MODULI["loglog"][1](10.0 ** -X1)), r"\omega = r\log(1/r)", pos="above left", color="accent",
            size="footnotesize")
    c.label((X1, math.exp(-1 / 3)), r"\omega = 3r^{2/3}", pos="above left", size="footnotesize")
