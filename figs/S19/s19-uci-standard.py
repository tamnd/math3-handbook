"""S19, Chapter 5, fig:uci-standard (01-uci-standard.md).

Three angles in standard position: 120 degrees, -45 degrees and 405 degrees. The angles -45 and 315 share the terminal
side, and 405 = 45 + 360 ends on the ray of 45 degrees.
"""
from mhb.figlib import figure

from uci_draw import P, sweep

assert (405 - 45) % 360 == 0 and (-45 - 315) % 360 == 0


@figure("s19-uci-standard", size=(5.2, 1.9), panels=3, alt="Three panels. Each has axes and an angle in standard position: the initial side on the positive x-axis and an arc arrow to the terminal side. Left: 120 degrees, counterclockwise into the second quadrant. Middle: -45 degrees, clockwise into the fourth quadrant. Right: 405 degrees, one full turn and then 45 degrees more.")
def standard(a, b, c):
    for k, deg, name in ((a, 120, "120^\\circ"), (b, -45, "-45^\\circ"), (c, 405, "405^\\circ")):
        k.axes(-1.2, 1.2, -1.2, 1.2, xticks=(), yticks=(), zero="")
        k.segment((0, 0), (1.0, 0), color="ink", width=1.2)
        k.segment((0, 0), P(deg), color="accent", width=1.2)
        m = sweep(k, deg, r=0.3)
        k.label(P(deg / 2 if abs(deg) < 360 else 22, 0.55), name, size="footnotesize", color="accent")
