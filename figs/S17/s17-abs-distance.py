"""S17, Chapter 4, fig:abs-distance (01-abs-distance.md).

(a) Number line, the points -2 and 3 at distance |-2 - 3| = 5. (b) The points -4 and -1 at distance |-4 - (-1)| = 3.
"""
from mhb.figlib import WIDE, figure

assert abs(-2 - 3) == 5 and abs(-4 - (-1)) == 3


@figure("s17-abs-distance", size=(WIDE, 1.5), panels=2, cols=1, share=False, aspect="auto", alt="Two number lines from -5 to 5. On the first, the points -2 and 3 are marked and a brace above the segment between them carries the number 5. On the second, the points -4 and -1 are marked and the brace carries the number 3.")
def distance(a, b):
    for p, (u, v) in ((a, (-2, 3)), (b, (-4, -1))):
        p.number_line(-5, 5)
        p.segment((u, 0), (v, 0), color="accent", width=2.2)
        p.point((u, 0), color="accent")
        p.point((v, 0), color="accent")
        p.brace((u, 0.25), (v, 0.25), label=str(abs(u - v)), size="footnotesize")
    a.caption = "$|-2 - 3| = 5$"
    b.caption = "$|-4 - (-1)| = 3$"
