"""A10, Chapter 4, fig:drvf-logarithm. The imaginary part of a logarithm of z along the unit circle.

Left: the circle, cut into four arcs. Right: the value over the angle t, continued along the circle from 0. The
program follows the argument in small steps with cmath.phase and checks that it ends at 2 pi.
"""

from cmath import exp, phase
from math import cos, isclose, pi, sin

from mhb.figlib import FULL, figure

N = 200
value = 0.0
for k in range(N):
    value += phase(exp(2j * pi * (k + 1) / N) / exp(2j * pi * k / N))
assert isclose(value, 2 * pi)

ALT = ("Left: the unit circle, cut into four arcs of two alternating colors, with the point 1 marked and an arrow "
       "counterclockwise. Right: the imaginary part of the logarithm over the angle t. Four pieces of a line rise from "
       "0 to 2 pi. A dashed vertical arrow at the end marks the jump of 2 pi.")

COL = ["accent", "ink", "accent", "ink"]


@figure("a10-drvf-logarithm", size=(FULL, 2.4), alt=ALT)
def logarithm(c):
    r = 1.0
    for k in range(4):
        c.arc((0, 0), r, k * 90, (k + 1) * 90, color=COL[k], width=1.1)
    for k in range(1, 4):
        c.point((r * cos(k * pi / 2), r * sin(k * pi / 2)), color="ink", r=1.4)
    c.point((r, 0), "1", pos="right", color="ink", r=2.2)
    c.arc((0, 0), 0.62, 20, 75, color="muted", width=0.5, arrow="->")
    c.label((0.62 * cos(0.8), 0.62 * sin(0.8)), "t", pos="below left", color="muted")
    s, x0, y0 = 0.36, 2.2, -1.0
    c.arrow((x0 - 0.15, y0), (x0 + 2 * pi * s + 0.45, y0), color="muted", width=0.5)
    c.arrow((x0, y0 - 0.15), (x0, y0 + 2 * pi * s + 0.35), color="muted", width=0.5)
    c.label((x0 + 2 * pi * s + 0.45, y0), "t", pos="right", color="muted")
    c.label((x0 - 0.05, y0 + 2 * pi * s), r"2\pi", pos="left", size="footnotesize")
    c.label((x0 - 0.05, y0 + pi * s), r"\pi", pos="left", size="footnotesize")
    c.label((x0 + 2 * pi * s, y0 - 0.05), r"2\pi", pos="below", size="footnotesize")
    c.label((x0 + pi * s, y0 - 0.05), r"\pi", pos="below", size="footnotesize")
    c.segment((x0, y0 + 2 * pi * s), (x0 + 2 * pi * s, y0 + 2 * pi * s), color="light", width=0.5)
    for k in range(4):
        a, b = k * pi / 2 * s, (k + 1) * pi / 2 * s
        c.segment((x0 + a, y0 + a), (x0 + b, y0 + b), color=COL[k], width=1.1)
    for k in range(5):
        a = k * pi / 2 * s
        c.point((x0 + a, y0 + a), color="ink", r=1.4)
    c.arrow((x0 + 2 * pi * s, y0 + 0.05), (x0 + 2 * pi * s, y0 + 2 * pi * s - 0.08), color="accent", width=0.7,
            dash="dashed", label=r"2\pi", pos="right", at=0.5)
