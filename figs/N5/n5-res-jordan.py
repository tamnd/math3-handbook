"""N5, Chapter 6, fig:res-jordan.

The graph of sin t on [0, pi] and the chord 2t/pi on [0, pi/2], with its mirror image on [pi/2, pi]. The gap
sin t - 2t/pi is largest at t = arccos(2/pi) = 0.881, where it is about 0.211.

The method: the program samples the gap, checks that it is not negative, and finds its maximum and the place of it.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 20000
GAP = [(math.pi / 2 * k / N, math.sin(math.pi / 2 * k / N) - k / N) for k in range(N + 1)]
assert min(g for _, g in GAP) > -1e-12
T, G = max(GAP, key=lambda p: p[1])
assert abs(T - math.acos(2 / math.pi)) < 1e-3 and abs(T - 0.881) < 1e-3 and abs(G - 0.211) < 5e-4

ALT = ("The graph of sin theta for theta from 0 to pi, and below it two straight segments, from (0, 0) to (pi/2, 1) "
       "and from (pi/2, 1) to (pi, 0). The thin region between the graph and the segments is shaded, and a short "
       "vertical line marks its widest point near theta = 0.88.")


@figure("n5-res-jordan", size=(FULL * 0.55, 1.6), aspect="auto", alt=ALT)
def jordan(c):
    c.view(-0.35, 3.75, -0.25, 1.35)
    c.axes(0, 3.4, 0, 1.15, xlabel=r"\theta", ylabel="", xticks=[math.pi / 2, math.pi],
           xticklabels=[r"\frac{\pi}{2}", r"\pi"], yticks=[1], zero="0")
    sine = [(math.pi * k / 200, math.sin(math.pi * k / 200)) for k in range(201)]
    c.region(sine + [(math.pi / 2, 1)], color="accent", k=0.8)
    c.curve(sine, color="accent")
    c.segment((0, 0), (math.pi / 2, 1), color="ink")
    c.segment((math.pi / 2, 1), (math.pi, 0), color="ink")
    c.segment((T, 2 * T / math.pi), (T, math.sin(T)), color="ink", width=1.0)
    c.label((2.5, math.sin(2.5)), r"\sin \theta", pos="above right", size="footnotesize", color="accent")
    c.label((0.55, 2 * 0.55 / math.pi), r"\frac{2\theta}{\pi}", pos="below right", size="footnotesize")
