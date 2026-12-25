"""D14, Chapter 1, fig:tihi-gap. The intervals of the gap theorem for n = 3 and r(m) = 2^m.

The program computes the ends of the first three intervals, finds the first one without a halting time, and places a
number s at log log s.
"""

import math

from mhb.figlib import FULL, figure, tint

TIMES = [4, 13, 64]   # the halting times of the example
A = [4]               # the left ends a_j, with a_0 = n + 1 for n = 3
while len(A) < 3:
    A.append(2**A[-1] + 1)
ENDS = [2**A[0], 2**A[1]]
assert A == [4, 17, 131073] and ENDS == [16, 131072]
HIT = [[t for t in TIMES if a < t <= e] for a, e in zip(A, ENDS)] + [[t for t in TIMES if t > A[2]]]
assert HIT == [[13], [64], []]   # the third interval is the first free one, so t(3) = 131073


def ll(s):
    return math.log2(math.log2(s))


SPANS = [(ll(a), ll(e)) for a, e in zip(A, ENDS)] + [(ll(A[2]), math.log2(A[2]))]   # log log 2^m = log m
assert math.isclose(SPANS[0][1], 2) and math.isclose(SPANS[1][1], math.log2(17))
assert math.isclose(SPANS[2][1], 17, abs_tol=1e-4)

ALT = ("A horizontal axis for the number of steps with the marks 4, 16, 2 to the power 17 and 2 to the power 131073. "
       "Three dots on it mark the halting times 4, 13 and 64. Above the axis are three bars for three intervals. The "
       "left end of a bar does not belong to its interval, and the right end does. The first goes from 4 to 16 and "
       "is above the dot for 13. The second goes from 17 to 2 to the power 17 and is above the dot for 64. The third "
       "is in another color than the first two and about six times as long as the second. There is no dot below it, "
       "and its left end is marked as t(3).")


@figure("d14-tihi-gap", size=(FULL, 1.45), alt=ALT)
def gap(c):
    c.arrow((0.5, 0), (17.9, 0), width=0.5)
    for x, name in ((ll(4), "4"), (ll(16), "16"), (ll(2**17), "2^{17}"), (17, "2^{131073}")):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), name, pos="below", size="footnotesize")
    c.text((10.5, -0.15), "steps", pos="below", size="footnotesize")
    for t in TIMES:
        c.point((ll(t), 0), r=2.0)
    h = 0.22
    for j, (x0, x1) in enumerate(SPANS):
        y = 1.0
        free = j == 2
        d = 0.06 if j < 2 else 0.0   # the bars end a little apart
        c.polygon([(x0 + 0.06, y - h), (x1 - d, y - h), (x1 - d, y + h), (x0 + 0.06, y + h)],
                  fill=tint("accent", 0.6) if free else tint("ink", 0.8), color="accent" if free else "ink", width=0.6)
        c.label(((x0 + x1) / 2, y + h), f"I_{j}", pos="above", size="footnotesize")
        for t in HIT[j]:
            c.segment((ll(t), 0.12), (ll(t), y - h), color="muted", width=0.4, dash="dashed")
    c.text(((SPANS[2][0] + 17) / 2, 1.0), "free", size="footnotesize")
    c.arrow((SPANS[2][0], 2.15), (SPANS[2][0], 1.35), color="accent", width=0.8)
    c.label((SPANS[2][0], 2.15), "t(3) = 131\\,073", pos="above", size="footnotesize")
