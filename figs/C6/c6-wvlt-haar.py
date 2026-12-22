"""C6, Chapter 7, fig:wvlt-haar. Averages and half differences of the block signal.

The signal is (3, 5, 4, 8, 13, 11, 7, 5). Three steps give the averages (4, 6, 12, 6), (5, 9) and (7), and half the
differences (-1, -2, 1, 1), (-1, 3) and (-2). The program checks that each row comes back from the row below it, and
that the energy 478 is 8 * 7^2 + 8 * 2^2 + 4 * (1 + 9) + 2 * (1 + 4 + 1 + 1).
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

X = [3, 5, 4, 8, 13, 11, 7, 5]
MEAN, DIFF = [X], []
while len(MEAN[-1]) > 1:
    v = MEAN[-1]
    MEAN.append([(p + q) / 2 for p, q in zip(v[::2], v[1::2], strict=True)])
    DIFF.append([(p - q) / 2 for p, q in zip(v[::2], v[1::2], strict=True)])
assert MEAN[1:] == [[4, 6, 12, 6], [5, 9], [7]] and DIFF == [[-1, -2, 1, 1], [-1, 3], [-2]]
for up, m, d in zip(MEAN, MEAN[1:], DIFF, strict=False):
    assert up == [t for p, q in zip(m, d, strict=True) for t in (p + q, p - q)]
assert sum(t * t for t in X) == 478 == 8 * 49 + sum(2 ** (k + 1) * sum(t * t for t in d) for k, d in enumerate(DIFF))

ALT = ("Left: four rows of bars, going down. The first row has the eight values 3, 5, 4, 8, 13, 11, 7, 5. The next "
       "rows have the averages 4, 6, 12, 6, then 5, 9, then 7. Right, beside the last three rows: the half "
       "differences -1, -2, 1, 1, then -1, 3, then -2.")
GAP = 16


def bars(c, values, y, color):
    w = 8 / len(values)
    c.segment((0, y), (8, y), color="muted", width=0.5)
    for k, v in enumerate(values):
        c.path([(k * w, y), (k * w, y + v), (k * w + w, y + v), (k * w + w, y)], closed=True, color=color, width=0.7,
               fill=tint(color, 0.8), layer=1)
        c.label((k * w + w / 2, y + v), f"{v:g}", pos="above" if v > 0 else "below", size="footnotesize", gap=1.5)


@figure("c6-wvlt-haar", size=(FULL * 0.95, 3.3), panels=2, aspect="auto", alt=ALT)
def haar(a, b):
    for k, v in enumerate(MEAN):
        bars(a, v, -GAP * k, "accent")
    for k, v in enumerate(DIFF):
        bars(b, v, -GAP * (k + 1) + 4, "ink")
    for c in (a, b):
        c.view(-0.2, 8.2, -3 * GAP - 2, 16.5)
