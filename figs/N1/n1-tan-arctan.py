"""N1, Chapter 16, fig:elem-tan-arctan. The tangent on (-pi/2, pi/2) and its inverse, the arctangent.

Left: tan x = sin x / cos x with the asymptotes x = -pi/2 and x = pi/2. Right: arctan, which maps the whole line
onto (-pi/2, pi/2) and has the asymptotes y = -pi/2 and y = pi/2. The method: the program computes arctan by
bisection on tan, checks it against math.atan, checks arctan 1 = pi/4 and arctan(1/2) + arctan(1/3) = pi/4, and
checks tan' = 1 + tan^2 by a difference quotient.
"""

import math

from mhb.figlib import FULL, figure, style

P = math.pi


def arctan_b(y):
    a, b = -P / 2, P / 2
    for _ in range(200):
        m = (a + b) / 2
        if math.tan(m) < y:
            a = m
        else:
            b = m
    return (a + b) / 2


for y in (-30, -2, -0.5, 0, 0.3, 1, 7):
    assert abs(arctan_b(y) - math.atan(y)) < 1e-12
assert abs(arctan_b(1) - P / 4) < 1e-12 and abs(arctan_b(0.5) + arctan_b(1 / 3) - P / 4) < 1e-12
for x in (-1.2, 0, 0.7):
    h = 1e-6
    assert abs((math.tan(x + h) - math.tan(x - h)) / (2 * h) - (1 + math.tan(x) ** 2)) < 1e-6

ALT = ("Two panels. Left: the graph of tan x between the dashed vertical lines x = -pi/2 and x = pi/2; it rises "
       "from minus infinity to plus infinity through the origin. Right: the graph of arctan x for x from -6 to 6; "
       "it rises through the origin and flattens towards the dashed lines y = pi/2 and y = -pi/2.")


@figure("n1-tan-arctan", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.6), aspect="auto", alt=ALT)
def tan_arctan(a, b):
    ticks = [-P / 2, P / 2]
    names = [r"-\tfrac{\pi}{2}", r"\tfrac{\pi}{2}"]
    a.axes(-1.9, 1.9, -4, 4, xlabel="x", ylabel="", xticks=ticks, xticklabels=["", ""], yticks=[-2, 2], zero="")
    a.label((-P / 2, 0), names[0], pos="below left", size="footnotesize", gap=2.6)
    a.label((P / 2, 0), names[1], pos="below right", size="footnotesize", gap=2.6)
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    lim = math.atan(4)
    a.function(math.tan, -lim, lim, n=300, color="accent")
    for x in ticks:
        a.segment((x, -4), (x, 4), color="muted", width=style.CONSTR, dash="dashed")
    a.label((lim, 4), r"\tan", pos="right", color="accent", size="footnotesize")
    b.axes(-6, 6, -2, 2, xlabel="x", ylabel="", xticks=[-5, 5], yticks=ticks, yticklabels=["", ""], zero="")
    b.label((0, -P / 2), names[0], pos="below left", size="footnotesize", gap=2.6)
    b.label((0, P / 2), names[1], pos="above left", size="footnotesize", gap=2.6)
    b.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    for y in ticks:
        b.segment((-6, y), (6, y), color="muted", width=style.CONSTR, dash="dashed")
    b.function(arctan_b, -6, 6, n=300, color="accent")
    b.label((4.5, math.atan(4.5)), r"\arctan", pos="below right", color="accent", size="footnotesize")
