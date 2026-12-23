"""S2, Chapter 2, fig:count-opening. The opening story: (a) the caps of Ben's school, 7 bags of a hundred, 3 cups of ten and 5 loose caps; (b) a number line from 0 to 1000 with the place of 735 and the goal 1000.

Method: bag(), cup() and cap() of s2count, drawn 7, 3 and 5 times; the code checks that they make 735. In (b) line_with_ticks() from 0 to 1000 with a tick at each hundred, a point at 735 and a flag at 1000.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2count import bag, cap, cup
from s2kit import check, line_with_ticks

N = 735


ALT = ("(a) 735 caps: 7 bags marked 100, 3 cups marked 10 and 5 loose caps. (b) How far to 1000: a number line from "
       "0 to 1000 with a tick at each hundred, a dot at 735 and a flag at 1000.")


@figure("s2-count-opening", size=(FULL, 2.75), panels=2, cols=1, alt=ALT)
def opening(a, b):
    kid(a)
    kid(b)
    h, t, o = N // 100, N // 10 % 10, N % 10
    check("caps", 100 * h + 10 * t + o, N)
    x = 0.0
    for _ in range(h):
        bag(a, x, 0.0)
        x += 1.15
    x += 0.25
    for _ in range(t):
        cup(a, x, 0.0)
        x += 0.8
    x += 0.25
    for k in range(o):
        cap(a, x + 0.2 + (k % 3) * 0.34, 0.2 + (k // 3) * 0.34)
    a.path([(0, 0), (12.0, 0)], color=None)
    a.caption = "735 caps"
    X = line_with_ticks(b, 0, 1000, 0.0118, 100, every=1, size="footnotesize")
    b.point((X(N), 0), color="accent", r=2.4)
    b.label((X(N), 0.25), str(N), pos="above", size="large", color="accent", gap=1)
    fx = X(1000)
    b.segment((fx, 0.0), (fx, 1.0), color="ink", width=0.8)
    b.polygon([(fx, 1.0), (fx + 0.55, 0.85), (fx, 0.7)], color="ink", width=0.6, fill="accent")
    b.caption = "how far to 1000?"
