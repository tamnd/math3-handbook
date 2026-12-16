"""G1, Chapter 2, fig:tmap-projection. The projection (x, y) -> x is open and not closed.

The hyperbola H = {xy = 1} is closed in the plane, as the preimage of {1} under the continuous map xy. Its image under
the projection is R minus {0}, which is not closed. The program checks points of H and that their projections reach
every x != 0 drawn and approach 0.
"""

from mhb.figlib import FULL, figure

XM = 3.0
LEFT = [-XM + k * (XM - 1 / XM) / 200 for k in range(201)]
RIGHT = [1 / XM + k * (XM - 1 / XM) / 200 for k in range(201)]
for x in LEFT + RIGHT:
    assert abs(x * (1 / x) - 1) < 1e-12
assert min(abs(x) for x in LEFT + RIGHT) <= 1 / XM + 1e-12
ALT = ("The x and y axes, with the two branches of the hyperbola xy = 1 in the first and third quadrants. Thin "
       "vertical lines drop from points of the hyperbola to the x-axis. The x-axis is drawn thick on both sides of "
       "the origin, with a hollow dot at 0, which is not in the image.")


@figure("g1-tmap-projection", size=(FULL, 2.2), alt=ALT)
def projection(c):
    c.view(-XM - 0.2, XM + 0.3, -XM, XM)
    c.axes(-XM, XM, -XM, XM, xlabel="x", ylabel="y", xticks=(), yticks=())
    c.curve([(x, 1 / x) for x in LEFT], color="ink")
    c.curve([(x, 1 / x) for x in RIGHT], color="ink")
    for x in (-2.5, -1.2, -0.5, 0.4, 0.8, 1.6, 2.6):
        c.segment((x, 1 / x), (x, 0), color="muted", width=0.5, dash="dashed")
    c.segment((-XM, 0), (-0.05, 0), color="accent", width=2.4)
    c.segment((0.05, 0), (XM, 0), color="accent", width=2.4)
    c.point((0, 0), r=1.7, hollow=True, color="accent")
    c.label((1.4, 1 / 1.4), "xy = 1", pos="above right", size="footnotesize", gap=3)
