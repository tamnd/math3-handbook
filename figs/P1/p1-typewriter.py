"""P1, Chapter 10, fig:lln-typewriter. The typewriter sequence of ex:lln-typewriter, the first 14 variables.

Piece number n is [j/2^k, (j+1)/2^k] with n + 1 = 2^k + j, 0 <= j < 2^k. Row n shows the interval [0, 1] in light
grey and the piece in the accent colour. A grey vertical line marks omega = 0.6. The program checks that the
pieces of each generation cover [0, 1] and that the line meets the pieces n = 2, 5 and 11.
"""

from mhb.figlib import FULL, figure, style

N = 14


def piece(n):
    k = (n + 1).bit_length() - 1
    j = n + 1 - 2 ** k
    return j / 2 ** k, (j + 1) / 2 ** k, k


PIECES = [piece(n) for n in range(1, N + 1)]
for k in (1, 2, 3):
    ends = sorted((a, b) for a, b, g in PIECES if g == k)
    assert ends[0][0] == 0 and ends[-1][1] == 1 and all(ends[i][1] == ends[i + 1][0] for i in range(len(ends) - 1))
HITS = [n for n, (a, b, _) in enumerate(PIECES, 1) if a <= 0.6 <= b]
assert HITS == [2, 5, 11]
GAP = 0.18  # the step between rows, in the units of the omega axis

ALT = ("Fourteen rows, one for each n, over the interval from 0 to 1. Each row has a short dark bar: the first two "
       "rows have halves, the next four have quarters, the last eight have eighths, and in each group the bar moves "
       "from left to right. A vertical line at 0.6 crosses a bar in rows 2, 5 and 11.")


@figure("p1-typewriter", size=(FULL, 2.9), aspect="auto", alt=ALT)
def typewriter(a):
    top = N * GAP
    for n, (lo, hi, k) in enumerate(PIECES, 1):
        y = top - (n - 1) * GAP
        a.segment((0, y), (1, y), color="light", width=style.GRID)
        a.segment((lo, y), (hi, y), color="accent", width=2.2)
        a.label((0, y), str(n), pos="left", size="scriptsize", gap=4)
    for n in (2, 6):
        y = top - (n - 0.5) * GAP
        a.segment((-0.02, y), (1.02, y), color="muted", width=style.CONSTR, dash="dotted")
    a.segment((0.6, -0.05), (0.6, top + 0.1), color="muted", width=style.CONSTR)
    for n in HITS:
        a.point((0.6, top - (n - 1) * GAP), r=1.4)
    a.label((-0.06, top + GAP), "n", pos="left", size="footnotesize")
    a.segment((0, -0.05), (1, -0.05), color="ink", width=style.AXIS)
    for t, s in ((0, "0"), (0.5, r"\tfrac12"), (0.6, "0.6"), (1, "1")):
        a.tick((t, -0.05), length=2.5)
        a.label((t, -0.05), s, pos="below", size="scriptsize")
    a.label((1.04, -0.05), r"\omega", pos="right", size="footnotesize")
