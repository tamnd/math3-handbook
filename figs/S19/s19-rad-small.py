"""S19, Chapter 6, fig:rad-small (04-rad-small.md).

The graphs of y = sin x, y = x and y = tan x for 0 <= x <= 1.2. Near 0 the three graphs are close; the line y = x
lies between the other two.
"""
import math

from mhb.figlib import figure

for i in range(1, 120):
    t = i / 100
    assert math.sin(t) < t < math.tan(t)
assert abs(math.sin(0.1) - 0.1) < 2e-4


@figure("s19-rad-small", size=(2.8, 2.6), alt="Axes with x from 0 to 1.2. Three curves start at the origin: the graph of tan x bends upward and is highest, the line y = x is in the middle, and the graph of sin x bends downward and is lowest. Near the origin the three curves almost coincide.")
def small(k):
    k.axes(0, 1.2, 0, 2.0, xticks=(0.5, 1), yticks=(0.5, 1, 1.5, 2), zero="0")
    k.function(math.tan, 0, 1.1, color="ink")
    k.function(lambda t: t, 0, 1.2, color="muted", dash="dashed")
    k.function(math.sin, 0, 1.2, color="accent")
    k.label((1.1, math.tan(1.1)), "y = \\tan x", pos="left", size="footnotesize")
    k.label((1.22, 1.2), "y = x", pos="right", size="footnotesize")
    k.label((1.22, math.sin(1.2)), "y = \\sin x", pos="right", size="footnotesize", color="accent")
