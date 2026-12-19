"""S17, Chapter 6, fig:finv-cube (03-finv-mirror.md).

y = x^3 (solid) and y = cbrt(x) (dashed), meeting at (-1, -1), (0, 0) and (1, 1); y = x dotted.
"""
from mhb.figlib import figure

cbrt = lambda y: y ** (1 / 3) if y >= 0 else -((-y) ** (1 / 3))
for t in (-1, 0, 1):
    assert t ** 3 == t and abs(cbrt(t) - t) < 1e-12


@figure("s17-finv-cube", size=(3.2, 3.2), aspect="equal", alt="The solid curve y = x cubed and the dashed curve y = cube root of x are mirror images in the dotted line y = x. They cross at (-1, -1), at the origin and at (1, 1).")
def cube(a):
    a.axes(-2.6, 2.6, -2.6, 2.6, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], zero="")
    a.segment((-2.4, -2.4), (2.4, 2.4), color="muted", dash="dotted")
    a.function(lambda x: x ** 3, -1.35, 1.35, color="ink")
    a.function(cbrt, -2.45, 2.45, n=600, color="accent", dash="dashed")
    a.point((-1, -1), "(-1, -1)", pos="below right", size="footnotesize")
    a.point((0, 0), color="ink")
    a.point((1, 1), "(1, 1)", pos="above left", size="footnotesize")
    a.label((1.3, 1.3 ** 3), "y = x^3", pos="right", size="footnotesize")
    a.label((2.4, cbrt(2.4)), "y = \\sqrt[3]{x}", pos="below", color="accent", size="footnotesize")
