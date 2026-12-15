"""A2, Chapter 1, fig:fld-q-span. The numbers a + b sqrt(2) with whole a and b fill the line more and more densely.

Row n shows the numbers a + b sqrt(2) in [0, 1] with whole numbers a, b and |b| <= n. Over Q, the numbers 1 and sqrt(2)
are independent (sqrt(2) is irrational), so a + b sqrt(2) is 0 only for a = b = 0, and the numbers of a row are all
different; there are 2n + 1 of them, one for each b. As n grows they come close to every point of [0, 1]: the largest
gap shrinks. Their Q-span, Q(sqrt 2), is a plane over Q that lies in the line R. The program checks the count and that
the largest gap decreases.
"""

import math

from mhb.figlib import FULL, figure, style

R2 = math.sqrt(2)
ROWS = [1, 3, 8, 20]


def row(n):
    out = []
    for b in range(-n, n + 1):
        a = -math.floor(b * R2)       # the one whole a with a + b sqrt 2 in [0, 1)
        out.append(a + b * R2)
    return sorted(out)


GAPS = []
for n in ROWS:
    xs = row(n)
    assert len(xs) == 2 * n + 1 and len(set(round(x, 12) for x in xs)) == 2 * n + 1
    GAPS.append(max(q - p for p, q in zip([0.0] + xs, xs + [1.0])))
assert all(GAPS[i + 1] < GAPS[i] for i in range(len(GAPS) - 1))

ALT = ("Four number lines from 0 to 1, one above the other. On the line for b up to 1 there are three dots, on the "
       "line for b up to 3 there are seven, then seventeen, then forty-one. The dots are the numbers a + b times "
       "the square root of 2 with whole a and b, and they spread more and more evenly over the interval.")


@figure("a2-fld-q-span", size=(FULL, 1.7), aspect="auto", alt=ALT)
def q_span(c):
    for i, n in enumerate(ROWS):
        y = -i * 0.5
        c.segment((0, y), (5, y), color="muted", width=style.AXIS)
        for x in row(n):
            c.point((5 * x, y), r=1.3, color="series1")
        c.label((0, y), rf"|b| \le {n}", pos="left", size="footnotesize")
    for t, s in ((0, "0"), (1, "1")):
        c.tick((5 * t, -1.5), length=3.0)
        c.label((5 * t, -1.5), s, pos="below", size="footnotesize")
    x = R2 - 1
    c.label((5 * x, 0), r"\sqrt{2} - 1", pos="above", size="footnotesize")
