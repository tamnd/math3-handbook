"""S17, Chapter 5, fig:fcomp-away (05-fcomp-iterate.md).

(a) f(x) = 2x - 2 from 2.5: 2.5, 3, 4, 6 move away from 2. (b) f(x) = -x/2 + 3 from 4: 4, 1, 2.5, 1.75, 2.125 spiral to 2.
"""
from mhb.figlib import FULL, figure

fa = lambda x: 2 * x - 2
fb = lambda x: -x / 2 + 3


def web(f, x0, n):
    pts = [(x0, x0)]
    x = x0
    for _ in range(n):
        y = f(x)
        pts += [(x, y), (y, y)]
        x = y
    return pts


assert fa(2) == 2 and fb(2) == 2
assert [p[1] for p in web(fa, 2.5, 3)[1::2]] == [3, 4, 6]
assert [p[1] for p in web(fb, 4, 4)[1::2]] == [1, 2.5, 1.75, 2.125]


@figure("s17-fcomp-away", size=(FULL, 2.8), panels=2, share=False, aspect="equal", alt="Left: a steep line y = 2x - 2 and the dotted line y = x cross at (2, 2). A staircase path starts at (2.5, 2.5) and climbs away from the crossing. Right: a falling line y = -x/2 + 3 crosses the dotted line y = x at (2, 2). A path starts at (4, 4) and turns around the crossing in a square spiral that closes in on it.")
def away(a, b):
    a.axes(-0.5, 7, -0.5, 7, xticks=[2, 4, 6], yticks=[2, 4, 6], zero="")
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    a.segment((-0.3, -0.3), (6.8, 6.8), color="muted", dash="dotted")
    a.function(fa, 0.8, 4.4, color="ink")
    a.polyline(web(fa, 2.5, 3), color="accent", width=0.9)
    a.point((2.5, 2.5), color="accent")
    a.point((2, 2), "(2, 2)", pos="right", size="footnotesize")
    a.caption = "away from 2"
    b.axes(-0.5, 7, -0.5, 7, xticks=[2, 4, 6], yticks=[2, 4, 6], zero="")
    b.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    b.segment((-0.3, -0.3), (6.8, 6.8), color="muted", dash="dotted")
    b.function(fb, -0.3, 6.8, color="ink")
    b.polyline(web(fb, 4, 7), color="accent", width=0.9)
    b.point((4, 4), color="accent")
    b.point((2, 2), color="ink")
    b.caption = "around 2 and closer"
