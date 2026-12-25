"""T8, Chapter 11, fig:dmet-zero-one. The map x -> 3x stretches an interval of length 1/9 over the whole circle.

The set E fills the interval up to one small gap. The program follows the ends of the interval and of the gap with exact
fractions and checks that the gap has the same share in all three rows.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

START = [Fr(4, 9), Fr(4, 9) + Fr(1, 9) * Fr(30, 100), Fr(4, 9) + Fr(1, 9) * Fr(38, 100), Fr(5, 9)]
ROWS = [START]
for _ in range(2):
    last = ROWS[-1]
    whole = 3 * last[0] // 1
    ROWS.append([3 * x - whole for x in last])
for left, gap0, gap1, right in ROWS:
    assert 0 <= left < gap0 < gap1 < right <= 1
    assert (gap1 - gap0) / (right - left) == Fr(8, 100)
assert ROWS[2][0] == 0 and ROWS[2][3] == 1

ALT = ("Three rows, each a line from 0 to 1. In the first row a short bar of length one ninth in the middle is dark up to a small gap. In "
       "the second row the bar is three times as long, and in the third it covers the whole line. The gap grows with it. Dashed "
       "lines join the ends of the bars, and arrows with the label x to 3x lead from row to row.")


@figure("t8-dmet-zero-one", size=(4.9, 2.1), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.05, 1.22, -0.55, 2.75)
    for k, (left, gap0, gap1, right) in enumerate([[float(x) for x in row] for row in ROWS]):
        y = 2.2 - k
        c.segment((0, y), (1, y), color="muted", width=0.5)
        for x in (0, 1):
            c.tick((x, y))
        if k < 2:
            low = [float(x) for x in ROWS[k + 1]]
            c.segment((left, y - 0.13), (low[0], y - 0.87), color="muted", width=0.4, dash="dashed")
            c.segment((right, y - 0.13), (low[3], y - 0.87), color="muted", width=0.4, dash="dashed")
            c.arrow((1.06, y - 0.12), (1.06, y - 0.88), color="ink", width=0.6)
            c.label((1.06, y - 0.5), r"x \mapsto 3x", pos="right", size="footnotesize")
        for a, b in ((left, gap0), (gap1, right)):
            c.polygon([(a, y - 0.13), (b, y - 0.13), (b, y + 0.13), (a, y + 0.13)], color=None, fill="accent")
        c.polygon([(left, y - 0.13), (right, y - 0.13), (right, y + 0.13), (left, y + 0.13)], color="ink", width=0.5)
    c.label((float(START[0] + START[3]) / 2, 2.33), r"3^{-2}", pos="above", size="footnotesize")
    c.label((0, 0.05), "0", pos="below", size="footnotesize")
    c.label((1, 0.05), "1", pos="below", size="footnotesize")
