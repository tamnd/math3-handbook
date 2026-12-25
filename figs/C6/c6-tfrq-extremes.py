"""C6, Chapter 6, fig:tfrq-extremes. The box and sin(pi t)/(pi t), and their transforms.

The transform of the box 1 on [-1/2, 1/2) is sinc(xi) = sin(pi xi)/(pi xi), and the transform of sinc is the box. The
program checks the first formula with the midpoint rule at five frequencies.
"""

import math

from mhb.figlib import FULL, figure


def sinc(x):
    return 1.0 if x == 0 else math.sin(math.pi * x) / (math.pi * x)


for xi in (0, 0.3, 1, 1.5, 4.2):
    m = 20000
    assert abs(sum(math.cos(2 * math.pi * xi * ((j + 0.5) / m - 0.5)) for j in range(m)) / m - sinc(xi)) < 1e-6

ALT = ("Two rows. Top left: the box of height 1 between -1/2 and 1/2. Top right: its transform, a wave with the "
       "height 1 at 0 and slowly falling side waves. Bottom left: the same wave as a window. Bottom right: its "
       "transform, the box.")


@figure("c6-tfrq-extremes", size=(FULL * 0.95, 2.4), panels=4, cols=2, share=False, aspect="auto", alt=ALT)
def extremes(a, b, c, d):
    names = ((r"t", r"g(t)"), (r"\xi", r"\hat g(\xi)")) * 2
    for p, (x, y), box in zip((a, b, c, d), names, (True, False, False, True), strict=True):
        p.axes(-5, 5, -0.3, 1.1, xlabel=x, ylabel=y, xticks=[-4, -2, 2, 4], yticks=[1], over=0.3, zero="", bare="y1")
        if box:
            for q, r in (((-5, 0), (-0.5, 0)), ((-0.5, 1), (0.5, 1)), ((0.5, 0), (5, 0))):
                p.segment(q, r, color="accent", width=1.2)
            for s in (-0.5, 0.5):
                p.segment((s, 0), (s, 1), color="accent", width=0.5, dash="dotted")
            p.label((0.5, 1), "1", pos="right", size="footnotesize", gap=3)
        else:
            p.function(sinc, -5, 5, n=400, color="accent", width=1.1)
            p.label((0.25, 1), "1", pos="right", size="footnotesize", gap=3)
