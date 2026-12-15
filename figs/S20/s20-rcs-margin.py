"""S20, Chapter 7, fig:rcs-margin (02-rcs-rabbits.md).

Leonardo's thirteen counts 1, 2, 3, 5, ..., 377 in a row: the start and the ends of months 1 to 12. For each count
from the third on, an arc goes from the count two places before it, over the count before it, to the count itself,
and shows the sum. The arcs alternate above and below the row so that they do not crowd.
"""
from mhb.figlib import FULL, figure

L = [1, 2]
while len(L) < 13:
    L.append(L[-1] + L[-2])
assert L[:4] == [1, 2, 3, 5] and L[-1] == 377 and len(L) == 13
DX = 1.0
NAMES = ["start"] + [str(k) for k in range(1, 13)]


def arc(c, x0, x1, up):
    s = 1 if up else -1
    pts = [(x0 + t / 20 * (x1 - x0), s * (0.3 + 0.55 * 4 * (t / 20) * (1 - t / 20))) for t in range(21)]
    c.path(pts, color="accent", arrow="->")


@figure("s20-rcs-margin", size=(FULL * 0.85, 1.7), alt="A row of thirteen numbers: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233 and 377. Under the row, small labels name the start and the months 1 to 12. Arcs, in turn above and below the row, go from each number to the number two places to its right, which is the sum of the two numbers before it.")
def margin(c):
    for i, v in enumerate(L):
        c.label((i * DX, 0), str(v), pos="center", size="footnotesize")
        c.text((i * DX, -1.35), NAMES[i], pos="center", size="scriptsize", color="muted")
    for k in range(2, 13):
        arc(c, (k - 2) * DX, k * DX, k % 2 == 0)
    c.text((-0.9, -1.35), "month", pos="left", size="scriptsize", color="muted")
