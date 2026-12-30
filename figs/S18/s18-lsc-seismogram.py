"""S18, Chapter 11, fig:lsc-seismogram (04-lsc-earthquakes.md).

Two seismograms drawn at one scale, recorded 100 km from the centre. Trace y = A exp(-((t - 4)/2)^2) sin(5t) up to its
largest swing A. The bar goes from the middle line to the highest point. (a) A = 1 mm, magnitude log(1/0.001) = 3. (b) A = 10 mm, magnitude 4.
"""
import math

from mhb.figlib import FULL, figure

M = lambda A: math.log10(A / 0.001)
assert abs(M(1) - 3) < 1e-12 and abs(M(10) - 4) < 1e-12
w = lambda A: (lambda t: A * math.exp(-((t - 4) / 2) ** 2) * math.sin(5 * t))
TOP = max(w(1)(k / 1000) for k in range(10001))
assert 0.97 < TOP <= 1  # the largest swing is upwards
assert TOP == max(abs(w(1)(k / 1000)) for k in range(10001))


def trace(c, A):
    c.segment((0, 0), (10, 0), color="light", width=0.4)
    c.function(w(A), 0, 10, n=600, color="ink", width=0.6)
    c.segment((10.4, 0), (10.4, A), color="accent", width=0.6)
    c.label((10.4, A), f"{A}\\text{{ mm}}", pos="right", size="scriptsize", color="accent")
    c.view(-0.3, 13.5, -10.5, 10.5)


@figure("s18-lsc-seismogram", size=(FULL, 1.45), panels=2, aspect="auto", alt="Two wiggly traces drawn at the same scale. In the left panel the trace swings at most 1 millimetre from its centre line. In the right panel the swing reaches 10 millimetres. A bar on the right of each trace goes from the centre line to the height of the largest swing.")
def fig(a, b):
    trace(a, 1)
    a.caption = "$M = 3$"
    trace(b, 10)
    b.caption = "$M = 4$"
