"""N1, Chapter 1, fig:reals-nested-intervals. Nested intervals, and nested open intervals with no common point.

(a) Five closed intervals [a_n, b_n], each inside the one before, one per row; the left ends rise, the right ends
fall, and the dashed line at s = sup a_n meets every row. (b) The open intervals (0, 1/n) for n = 1 to 6, with open
ends; the dashed line at 0 meets none of them. The method: the program checks the nesting and that s lies in every
closed interval and that 0 lies in no open one.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

CLOSED = [(0.0, 4.0), (0.6, 3.4), (1.2, 3.0), (1.5, 2.5), (1.65, 2.15)]
for (a0, b0), (a1, b1) in zip(CLOSED, CLOSED[1:]):
    assert a0 <= a1 <= b1 <= b0
S = max(a for a, _ in CLOSED)
assert all(a <= S <= b for a, b in CLOSED)
OPEN = [(Fraction(0), Fraction(1, n)) for n in range(1, 7)]
assert all(not (a < 0 < b) for a, b in OPEN)
W = 4.0   # one unit of (b) is 4 cm, so that both panels have the same width

ALT = ("Two panels. On the left, five closed intervals drawn one below the other, each shorter and inside the one "
       "above, with filled dots at their ends; a dashed vertical line passes through all of them at the point s. "
       "On the right, six intervals that all start at 0 with open circles and end at 1, 1/2, 1/3 and so on; a "
       "dashed vertical line at 0 passes through the open circles and through no interval.")


@figure("n1-nested-intervals", size=(FULL, 1.7), panels=2, alt=ALT)
def nested(p, q):
    for k, (a, b) in enumerate(CLOSED):
        p.path([(a, -k * 0.55), (b, -k * 0.55)], color="ink", width=style.CURVE)
        p.point((a, -k * 0.55), r=1.6)
        p.point((b, -k * 0.55), r=1.6)
        p.label((-0.1, -k * 0.55), f"I_{k + 1}", pos="left", size="footnotesize")
    p.segment((S, 0.35), (S, -2.6), color="accent", width=style.CTRL, dash="dashed")
    p.label((S, -2.6), "s", pos="below", color="accent", gap=2)
    p.caption = "closed and bounded"
    for k, (a, b) in enumerate(OPEN):
        y = -k * 0.46
        q.path([(float(a) * W, y), (float(b) * W, y)], color="ink", width=style.CURVE)
        q.point((float(a) * W, y), hollow=True, r=1.8)
        q.point((float(b) * W, y), hollow=True, r=1.8)
        q.label((float(b) * W, y), rf"\tfrac{{1}}{{{k + 1}}}" if k else "1", pos="right", size="footnotesize")
    q.segment((0, 0.35), (0, -2.6), color="accent", width=style.CTRL, dash="dashed")
    q.label((0, -2.6), "0", pos="below", color="accent", gap=2)
    q.caption = r"$(0, 1/n)$: open"
