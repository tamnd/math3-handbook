"""N1, Chapter 5, fig:cont-x-sin-inv-x. The function x sin(1/x) between the lines y = x and y = -x.

The graph of x sin(1/x) on [-0.4, 0.4] (Chapter 16 defines sin), with the value 0 at x = 0. Since |sin t| <= 1, the
graph lies between the dashed lines y = x and y = -x, and the squeeze gives the limit 0 at 0, so the function is
continuous there although it oscillates infinitely often. The program checks |x sin(1/x)| <= |x| on the samples.
"""

import math

from mhb.figlib import FILL, WIDE, figure, style


def f(x):
    return x * math.sin(1 / x) if x != 0 else 0.0


assert all(abs(f(x)) <= abs(x) + 1e-15 for x in [k / 1000 - 0.4 for k in range(801)])


@figure("n1-x-sin-inv-x", size=(WIDE, 2.4), aspect="auto", alt="A curve that oscillates between two dashed lines through the origin, with swings that shrink to zero at the origin.")
def x_sin(c):
    c.axes(-0.4, 0.4, -0.4, 0.4, xlabel="x", ylabel="y", xticks=[-0.4, -0.2, 0.2, 0.4], yticks=[-0.2, 0.2], zero="",
           halo=["x-0.2"])
    c.label((0, -0.03), "0", pos="below left", size="footnotesize", gap=2)
    c.segment((-0.4, -0.4), (0.4, 0.4), color="muted", width=style.CTRL, dash="dashed")
    c.segment((-0.4, 0.4), (0.4, -0.4), color="muted", width=style.CTRL, dash="dashed")
    # the swings near 0 are dense; the curve goes under the axes so that the x axis shows through them
    c.function(f, 0.004, 0.4, n=4000, color="accent", layer=FILL)
    c.function(f, -0.4, -0.004, n=4000, color="accent", layer=FILL)
    c.point((0, 0), color="accent", r=1.5)
    c.label((0.33, 0.33), "y = x", pos="above left", size="footnotesize")
    c.label((0.33, -0.33), "y = -x", pos="below left", size="footnotesize")
