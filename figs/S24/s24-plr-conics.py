"""S24, Chapter 7, fig:plr-conics (05-plr-conics.md).

The conics r = ep / (1 - e cos theta) with p = 1: the focus F at the pole and the directrix x = -1. (a) The ellipse
e = 1/2, with the vertices (1, 0) and (-1/3, 0), and the parabola e = 1, with the vertex (-1/2, 0). (b) The hyperbola
e = 2: r > 0 for pi/3 < theta < 5 pi/3 gives the branch around F, with the vertex (-2/3, 0); r < 0 for
-pi/3 < theta < pi/3 gives the far branch (ink), with the vertex (-2, 0). The centre is (-4/3, 0), and the asymptotes
have the slopes +-sqrt 3, the directions +-pi/3.
"""
import math

from mhb.figlib import WIDE, figure


def pt(e, t):
    r = e / (1 - e * math.cos(t))
    return (r * math.cos(t), r * math.sin(t))


def run(e, t0, t1, n=600):
    return [pt(e, t0 + (t1 - t0) * i / n) for i in range(n + 1)]


assert abs(pt(2, 0)[0] + 2) < 1e-12 and abs(pt(2, math.pi)[0] + 2 / 3) < 1e-12
X0 = -4 / 3
assert abs(pt(2, 0.3)[1] ** 2 - ((pt(2, 0.3)[0] - X0) ** 2 / (4 / 9) - 1) * (4 / 3)) < 1e-9

ALT = ("Two panels with the focus F at the origin and the dashed directrix x = -1. Panel a: an ellipse from (-1/3, 0) "
       "to (1, 0) around F, and a parabola with its vertex at (-1/2, 0) opening to the right around the ellipse. "
       "Panel b: a hyperbola. One branch opens to the right around F with its vertex at (-2/3, 0). The other, darker "
       "branch lies left of the directrix with its vertex at (-2, 0) and opens to the left. Two dashed lines through "
       "(-4/3, 0) are the asymptotes.")


@figure("s24-plr-conics", size=(WIDE, 2.0), panels=2, aspect="equal", alt=ALT)
def conics(a, b):
    a.view(-1.4, 3.0, -1.8, 1.8)
    a.axes(-1.4, 2.6, -1.7, 1.5, xticks=(-1, 2), xticklabels=("", "2"), yticks=(), zero="")
    a.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2.6)   # off the directrix
    a.segment((-1, -1.8), (-1, 1.8), color="ink", dash="dashed")
    a.curve(run(0.5, 0, 2 * math.pi))
    a.curve(run(1.0, 0.45, 2 * math.pi - 0.45), color="ink")
    a.point((0, 0), "F", pos="below right")
    a.label((1.0, 0.0), r"e = \tfrac{1}{2}", pos="above right", size="footnotesize")
    a.label(((1.6 ** 2 - 1) / 2, 1.6), "e = 1", pos="right", size="footnotesize")
    a.caption = r"$e = \tfrac{1}{2}$ and $e = 1$"
    b.view(-3.6, 0.8, -1.8, 1.8)
    b.axes(-3.6, 0.5, -1.7, 1.5, ylabel="", xticks=(-2, -1), xticklabels=("", ""), yticks=(), zero="")
    # the y and the -2 go to the right, off the branches; the -1 goes left of the directrix, with a halo on the
    # asymptote
    b.label((0, 1.85), "y", pos="below right", gap=2)
    b.label((-2, 0), "-2", pos="below right", size="footnotesize", gap=2.6)
    b.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2.6, halo=True)
    b.segment((-1, -1.8), (-1, 1.8), color="ink", dash="dashed")
    s = math.sqrt(3)
    for m in (s, -s):
        b.line((X0, 0), (X0 + 1, m), color="muted", dash="dashed")
    eps = 0.05
    b.curve(run(2, math.pi / 3 + eps, 5 * math.pi / 3 - eps))
    b.curve(run(2, -math.pi / 3 + eps, math.pi / 3 - eps), color="ink")
    b.point((0, 0), "F", pos="below right")
    b.caption = r"$e = 2$"
