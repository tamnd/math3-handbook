"""N23, Chapter 7, fig:hygf-cut. The disc |z| < 1, the cut [1, infinity), and the segment from 0 to a point z.

The program checks that 1 - zt is not in (-infinity, 0] for the points zt of the segment.
"""

import math

from mhb.figlib import FULL, figure

Z = complex(1.75, 1.1)
T = 0.72
for _j in range(1001):
    _w = 1 - Z * _j / 1000
    assert not (abs(_w.imag) < 1e-12 and _w.real <= 0)
assert abs(Z) > 1 and abs(T * Z) > 1

ALT = ("The complex plane with a light disc of radius 1 around 0. A thick line starts at 1 and goes to the right on the "
       "real axis. A segment goes from 0 through the disc to a point z outside, above the thick line, with a point zt on it.")


@figure("n23-hygf-cut", size=(FULL * 0.7, 2.4), alt=ALT)
def cut(c):
    c.view(-1.7, 3.2, -1.3, 1.6)
    c.path([(math.cos(math.radians(d)), math.sin(math.radians(d))) for d in range(0, 360, 2)], color="series1", width=0.7,
           dash="dashed", closed=True, fill="series1!12", layer=1)
    c.arrow((-1.6, 0), (3.15, 0), color="muted", width=0.5)
    c.arrow((0, -1.25), (0, 1.5), color="muted", width=0.5)
    c.segment((1, 0), (3.0, 0), color="series2", width=2.2)
    c.point((1, 0), color="series2")
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=3)
    c.label((0, 0), "0", pos="below left", size="footnotesize", gap=3)
    c.segment((0, 0), (Z.real, Z.imag), color="series3", width=1.1)
    c.point((T * Z.real, T * Z.imag), "zt", pos="above left", color="series3", size="small")
    c.point((Z.real, Z.imag), "z", pos="above right", color="series3", size="small")
    c.label((2.2, 0), r"[1, \infty)", pos="below", size="footnotesize", color="series2", gap=4)
    c.label((-0.5, -0.45), "|z| < 1", pos="center", size="footnotesize", color="series1")
