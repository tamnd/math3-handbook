"""S17, Chapter 2, fig:tr-opening (index.md).

(a) h(t) = 20t - 5t^2 on [0, 4] (solid) and h(t) + 15 on [0, 2 + sqrt 7] (dashed).
(b) d(t) = 6t on [0, 10] (solid) and 6(t - 3) - 10 on [3, 10] (dashed).
"""
import math

from mhb.figlib import FULL, figure

h = lambda t: 20 * t - 5 * t * t
t_land = 2 + math.sqrt(7)
assert h(2) == 20 and h(4) == 0 and abs(h(t_land) + 15) < 1e-9
d = lambda t: 6 * t
e = lambda t: 6 * (t - 3) - 10
assert e(3) == -10 and d(10) - e(10) == 28


@figure("s17-tr-opening", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt="Left: two arches of height against time; the dashed arch is the solid one raised by 15 and lands later. Right: two parallel rising lines of distance against time; the dashed line starts at time 3, 10 below the axis.")
def opening(a, b):
    a.axes(0, 5, 0, 37, xlabel="t", ylabel="h", xticks=[1, 2, 3, 4, 5], yticks=[10, 20, 30])
    a.function(h, 0, 4, color="ink")
    a.function(lambda t: h(t) + 15, 0, t_land, color="accent", dash="dashed")
    a.segment((2, 20), (2, 35), color="muted", dash="dotted", arrow="->")
    a.label((2, 27.5), "+15", pos="right", size="footnotesize", color="muted")
    a.caption = "from the ground and from 15 m"
    b.axes(0, 10.5, -12, 62, xlabel="t", ylabel="d", xticks=[3, 6, 9], yticks=[-10, 20, 40, 60])
    b.function(d, 0, 10, color="ink")
    b.function(e, 3, 10, color="accent", dash="dashed")
    b.label((8, d(8)), "d(t) = 6t", pos="above left", size="footnotesize")
    b.label((8, e(8)), "6(t - 3) - 10", pos="below right", size="footnotesize", color="accent")
    b.caption = "3 s later and 10 m behind"
