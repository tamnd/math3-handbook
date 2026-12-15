"""N2, Chapter 5, fig:chain-diagram.

The chain rule as a diagram: three boxes R^n, R^m and R^p, the map f from the first to the second, the map g from
the second to the third, each arrow with the derivative at its start point, and a lower arrow for the composition
g o f with its derivative Dg(b) o Df(a).

The method: the program checks the sizes of the matrices: J_g(b) is p x m and J_f(a) is m x n, so the product is
p x n, for the sizes n = 2, m = 3, p = 2 and random matrices.
"""

import numpy as np

from mhb.figlib import figure

n, m, p = 2, 3, 2
rng = np.random.default_rng(5)
JF, JG = rng.normal(size=(m, n)), rng.normal(size=(p, m))
assert (JG @ JF).shape == (p, n)
XS = (0.0, 3.2, 6.4)
W, H = 1.5, 1.1
ALT = ("Three rounded boxes side by side, labelled R^n, R^m and R^p, with a point a in the first, b = f(a) in the "
       "second and g(b) in the third. An arrow f from the first box to the second carries Df(a), and an arrow g "
       "from the second to the third carries Dg(b). A curved lower arrow from the first box to the third is "
       "labelled g o f, with the derivative D(g o f)(a) = Dg(b) o Df(a).")


@figure("n2-chain-diagram", size=(4.3, 1.9), alt=ALT)
def chain_diagram(c):
    names = (r"\mathbb{R}^n", r"\mathbb{R}^m", r"\mathbb{R}^p")
    pts = (r"\mathbf{a}", r"\mathbf{b}", r"\mathbf{g}(\mathbf{b})")
    for x, nm, pt in zip(XS, names, pts):
        c.rounded_rect(x - W / 2, -H / 2, x + W / 2, H / 2, 0.2, color="muted", width=0.6)
        c.label((x, H / 2), nm, pos="above")
        c.point((x, -0.05), pt, pos="below", color="accent")
    for i, (nm, d) in enumerate(((r"\mathbf{f}", r"D\mathbf{f}(\mathbf{a})"), (r"\mathbf{g}", r"D\mathbf{g}(\mathbf{b})"))):
        x0, x1 = XS[i] + W / 2 + 0.1, XS[i + 1] - W / 2 - 0.1
        c.arrow((x0, 0.15), (x1, 0.15), width=0.8)
        c.label(((x0 + x1) / 2, 0.15), nm, pos="above")
        c.label(((x0 + x1) / 2, 0.15), d, pos="below", color="muted", size="footnotesize")
    t = np.linspace(0, 1, 40)
    arc = [(XS[0] + (XS[2] - XS[0]) * s, -H / 2 - 0.1 - 0.75 * np.sin(np.pi * s)) for s in t]
    c.path(arc, color="accent", width=0.8, arrow="->")
    c.label((XS[1], -H / 2 - 0.85), r"\mathbf{g} \circ \mathbf{f}, \quad D\mathbf{g}(\mathbf{b}) \circ D\mathbf{f}(\mathbf{a})",
            pos="below", color="accent")
