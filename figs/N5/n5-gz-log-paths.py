"""N5, Chapter 12, fig:gz-log-paths.

Two paths from 1 to -1: the upper half of the unit circle and the lower half. The continuation of the principal
logarithm from 1 along the upper path ends with the value i pi at -1, and along the lower path with -i pi. The two
values differ by 2 pi i, the integral of dz/z over the closed curve that runs out along one path and back along the
other.

The method: the program continues log along each path by adding the principal logarithms of the ratios of 400
consecutive points, each ratio close to 1, and checks the two end values and their difference.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def continue_log(pts):
    v = 0j
    for p, q in zip(pts, pts[1:]):
        v += cmath.log(q / p)
    return v


UP = [cmath.exp(1j * math.pi * k / 400) for k in range(401)]
DOWN = [cmath.exp(-1j * math.pi * k / 400) for k in range(401)]
assert abs(continue_log(UP) - 1j * math.pi) < 1e-12
assert abs(continue_log(DOWN) + 1j * math.pi) < 1e-12
assert abs(continue_log(UP) - continue_log(DOWN) - 2j * math.pi) < 1e-12

ALT = ("The unit circle split into two halves. The upper half runs from 1 to -1 and is labelled i pi, a value of "
       "log(-1); the lower half, dashed, runs from 1 to -1 and is labelled -i pi, another value. The point 0 is a "
       "hollow dot.")


@figure("n5-gz-log-paths", size=(FULL * 0.42, 1.75), aspect="equal", alt=ALT)
def log_paths(c):
    c.view(-1.9, 1.9, -1.45, 1.45)
    c.axes(-1.6, 1.6, -1.25, 1.25, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    c.curve([(z.real, z.imag) for z in UP], color="accent")
    c.curve([(z.real, z.imag) for z in DOWN], color="ink", dash="dashed")
    c.arrow((math.cos(1.4), math.sin(1.4)), (math.cos(1.6), math.sin(1.6)), color="accent")
    c.arrow((math.cos(1.4), -math.sin(1.4)), (math.cos(1.6), -math.sin(1.6)), color="ink")
    c.point((0, 0), hollow=True)
    c.point((1, 0), label="1", pos="below right")
    c.point((-1, 0), label="-1", pos="below left")
    c.label((0.71, 0.71), r"i\pi", pos="above right", size="footnotesize")
    c.label((0.71, -0.71), r"-i\pi", pos="below right", size="footnotesize")
