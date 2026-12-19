"""S17, Chapter 6, fig:finv-meet (03-finv-mirror.md).

y = -x^3 (solid) and y = -cbrt(x) (dashed) meet at (-1, 1), (0, 0) and (1, -1); y = x dotted.
"""
from mhb.figlib import figure

cbrt = lambda y: y ** (1 / 3) if y >= 0 else -((-y) ** (1 / 3))
f = lambda x: -x ** 3
g = lambda x: -cbrt(x)
for t in (-1, 0, 1):
    assert abs(f(t) - g(t)) < 1e-12
assert f(1) == -1 and f(-1) == 1


@figure("s17-finv-meet", size=(3.2, 3.2), aspect="equal", alt="The falling solid curve y = -x cubed and the falling dashed curve y = -cube root of x cross at three points: (-1, 1), the origin and (1, -1). The dotted line y = x passes through the origin only.")
def meet(a):
    a.axes(-2.6, 2.6, -2.6, 2.6, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], zero="")
    a.segment((-2.4, -2.4), (2.4, 2.4), color="muted", dash="dotted")
    a.function(f, -1.35, 1.35, color="ink")
    a.function(g, -2.45, 2.45, n=600, color="accent", dash="dashed")
    a.point((-1, 1), "(-1, 1)", pos="above right", color="accent", size="footnotesize")
    a.point((0, 0), color="ink")
    a.point((1, -1), "(1, -1)", pos="below left", color="accent", size="footnotesize")
    a.label((1.3, f(1.3)), "y = -x^3", pos="right", size="footnotesize")
    a.label((-2.4, g(-2.4)), "y = -\\sqrt[3]{x}", pos="below", color="accent", size="footnotesize")
