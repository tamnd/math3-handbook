"""S20, Chapter 3, fig:gau-opening (index.md).

The numbers 1 to 5 and 96 to 100 in a row, with the numbers between them left out. Flat arcs join each number k
to its partner 101 - k, from the outside in, and each arc carries the pair sum 101.
"""
import math

from mhb.figlib import FULL, figure

left = [1, 2, 3, 4, 5]
right = [96, 97, 98, 99, 100]
X = {k: float(i) for i, k in enumerate(left)}
X.update({k: 7.0 + i for i, k in enumerate(right)})
CX = 5.5
for k in left:
    assert k + (101 - k) == 101 and abs((X[k] + X[101 - k]) / 2 - CX) < 1e-9    # each arc is centred


@figure("s20-gau-opening", size=(FULL, 1.9), alt="The numbers 1, 2, 3, 4, 5, then dots, then 96, 97, 98, 99, 100 in a row. Five nested arcs join 1 with 100, 2 with 99, 3 with 98, 4 with 97 and 5 with 96, and each arc is labelled 101. Below the row: 50 pairs of 101 make 5050.")
def opening(c):
    for k in left + right:
        c.label((X[k], 0), str(k), pos="center")
    c.label((CX, 0), r"\dots", pos="center")
    for k in left:
        r = CX - X[k]
        h = 0.55 * r
        pts = [(CX + r * math.cos(t), 0.45 + h * math.sin(t)) for t in [math.pi * i / 60 for i in range(61)]]
        c.path(pts, color="accent")
        c.label((CX, 0.45 + h), "101", pos="above", size="footnotesize", color="accent", gap=1.0)
    c.text((CX, -0.9), "50 pairs, each with the sum 101: $50 \\cdot 101 = 5050$", pos="center", size="small")
