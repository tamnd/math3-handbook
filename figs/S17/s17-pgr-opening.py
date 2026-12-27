"""S17, Chapter 10, fig:pgr-opening (index.md).

(a) A 30 by 20 card with corner squares of side x = 5 and the fold lines.
(b) V(x) = x(30 - 2x)(20 - 2x) on [0, 10], with its top near x = 3.92, V = 1056.3.
"""
import math

from mhb.figlib import FULL, figure

V = lambda x: x * (30 - 2 * x) * (20 - 2 * x)
top = (200 - math.sqrt(200 ** 2 - 4 * 12 * 600)) / 24
assert abs(top - 3.924) < 1e-3 and abs(V(top) - 1056.3) < 0.1
assert V(0) == 0 and V(10) == 0


@figure("s17-pgr-opening", size=(FULL, 2.8), panels=2, share=False, aspect="auto", alt="Left: a rectangular card 30 wide and 20 high with a square of side x marked in each corner and dotted fold lines between the squares. Right: the graph of the volume V for x from 0 to 10, rising from 0 to a top of about 1056 near x = 3.9 and falling back to 0 at x = 10.")
def opening(a, b):
    a.aspect = "equal"
    a.view(-4, 34, -4, 23)
    a.polygon([(0, 0), (30, 0), (30, 20), (0, 20)], color="ink")
    s = 5
    for (cx, cy) in [(0, 0), (30 - s, 0), (0, 20 - s), (30 - s, 20 - s)]:
        a.region([(cx, cy), (cx + s, cy), (cx + s, cy + s), (cx, cy + s)], color="muted")
        a.polygon([(cx, cy), (cx + s, cy), (cx + s, cy + s), (cx, cy + s)], color="accent")
    a.segment((s, s), (30 - s, s), color="muted", dash="dotted")
    a.segment((s, 20 - s), (30 - s, 20 - s), color="muted", dash="dotted")
    a.segment((s, s), (s, 20 - s), color="muted", dash="dotted")
    a.segment((30 - s, s), (30 - s, 20 - s), color="muted", dash="dotted")
    a.label((15, 20), "30", pos="above", size="footnotesize")
    a.label((30, 10), "20", pos="right", size="footnotesize")
    a.label((2.5, 0), "x", pos="below", color="accent", size="footnotesize")
    a.label((0, 2.5), "x", pos="left", color="accent", size="footnotesize")
    a.caption = "the card"
    b.axes(0, 10.6, 0, 1150, xticks=[2, 4, 6, 8, 10], yticks=[500, 1000], ylabel="V")
    b.function(V, 0, 10, color="accent")
    b.point((top, V(top)), "(3.9,\\ 1056)", pos="above right", color="accent", size="footnotesize")
    b.caption = "the volume $V(x)$"
