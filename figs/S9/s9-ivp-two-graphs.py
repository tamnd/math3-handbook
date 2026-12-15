"""S9, Chapter 11, fig:ivp-two-graphs. Two graphs side by side: (a) a proportional relationship y = 2x, a straight
line through 0; (b) an inverse proportion y = 12/x, a curve that never meets the axes."""

from mhb.figlib import FULL, figure
from _s9 import proportional_graph
from s9kit_ivp import inverse_graph


@figure("s9-ivp-two-graphs", size=(FULL, 2.3), panels=2, share=False, alt="Left: points on a straight line through 0 that goes up. Right: points on a curve that goes down and gets close to both axes.")
def two(a, b):
    proportional_graph(a, [1, 2, 3, 4, 6], 2, xmax=7, ymax=14, xstep=1, ystep=2, sx=0.5, sy=0.15)
    a.caption = r"direct: $y = 2 \times x$"
    inverse_graph(b, 12, [1, 2, 3, 4, 6, 12], xmax=13, ymax=13, xstep=1, ystep=1, sx=0.27, sy=0.16)
    b.caption = r"inverse: $y = 12 \div x$"
