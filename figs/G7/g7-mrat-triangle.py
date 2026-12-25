"""G7, Chapter 3, fig:mrat-triangle. Two dominant rational maps, their composition, and the maps of the function fields.

As an example the program composes phi(t) = t^2 and psi(u) = 1/(u + 1) with exact fractions. It checks that the pullback of
the composition is the composition of the pullbacks in the opposite order, for the function h(v) = v + 1/v.
"""

from fractions import Fraction as F

from mhb.figlib import figure

phi, psi, h = (lambda t: t * t), (lambda u: 1 / (u + 1)), (lambda v: v + 1 / v)
pull = lambda f: (lambda g: (lambda t: g(f(t))))
for t in (F(1, 2), F(3), F(-7, 5)):
    assert pull(lambda s: psi(phi(s)))(h)(t) == pull(phi)(pull(psi)(h))(t)

ALT = ("Two rows. Above, X, Y and Z with dashed arrows phi from X to Y and psi from Y to Z, and a long dashed arrow from X to Z "
       "labelled psi after phi. Below, k(X), k(Y) and k(Z) with arrows from right to left, labelled phi* and psi*, and a "
       "long arrow from k(Z) to k(X).")


@figure("g7-mrat-triangle", size=(3.8, 2.1), alt=ALT)
def triangle(c):
    w, h = 1.75, 0.42
    for x, v in ((-w, "X"), (0, "Y"), (w, "Z")):
        c.label((x, h), v, pos="center")
        c.label((x, -h), f"k({v})", pos="center")
    for x0, x1, m in ((-w, 0, r"\varphi"), (0, w, r"\psi")):
        c.arrow((x0 + 0.2, h), (x1 - 0.2, h), color="ink", dash="dashed")
        c.label(((x0 + x1) / 2, h), m, pos="above", size="footnotesize")
        c.arrow((x1 - 0.38, -h), (x0 + 0.38, -h), color="accent")
        c.label(((x0 + x1) / 2, -h), m + "^*", pos="below", size="footnotesize")
    for s, col, d in ((1, "ink", "dashed"), (-1, "accent", "solid")):
        y0, y1 = s * (h + 0.22), s * (h + 0.52)
        path = [(-w, y0), (-w, y1), (w, y1), (w, y0)]
        if s < 0:
            path.reverse()
        c.path(path, color=col, width=0.8, dash=d, arrow="->")
    c.label((0, h + 0.52), r"\psi \circ \varphi", pos="above", size="footnotesize")
    c.label((0, -h - 0.52), r"(\psi \circ \varphi)^* = \varphi^* \circ \psi^*", pos="below", size="footnotesize")
