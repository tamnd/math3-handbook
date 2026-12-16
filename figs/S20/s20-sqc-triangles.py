"""S20, Chapter 9, fig:sqc-triangles (02-sqc-squares-proof.md).

Three triangles of numbers for n = 4. Place (i, j), 1 <= j <= i <= 4, is row i from the top and position j in the row,
drawn at x = j - (i + 1)/2, y = -0.87(i - 1). The first triangle holds i, the second n - (i - j), the third
n - (j - 1). Each holds 1 + 4 + 9 + 16 = 30. Their sum at every place is 2n + 1 = 9 (fourth panel).
"""
from mhb.figlib import FULL, figure

n = 4
places = [(i, j) for i in range(1, n + 1) for j in range(1, i + 1)]
A = {p: p[0] for p in places}
B = {p: n - (p[0] - p[1]) for p in places}
C = {p: n - (p[1] - 1) for p in places}
for M in (A, B, C):
    assert sum(M.values()) == 30 and sorted(M.values()) == sorted(A.values())
assert all(A[p] + B[p] + C[p] == 2 * n + 1 for p in places) and len(places) == 10


def draw(c, M):
    for (i, j), v in M.items():
        c.label((j - (i + 1) / 2, -0.87 * (i - 1)), str(v), pos="center", size="small")
    c.polygon([(0, 0.55), (-2.3, -0.87 * 3 - 0.4), (2.3, -0.87 * 3 - 0.4)], color="muted", width=0.5)


@figure("s20-sqc-triangles", size=(FULL, 1.75), panels=4, alt="Four triangles of numbers with four rows. In the first, row i holds the number i, i times. The second and the third are the same triangle turned, so that the 4s lie along the right side and the left side. In the fourth, every place holds 9, the sum of the three numbers at that place.")
def triangles(a, b, c, d):
    for cv, M in ((a, A), (b, B), (c, C)):
        draw(cv, M)
        cv.caption = "$30$"
    draw(d, {p: 9 for p in places})
    d.caption = "$10 \\cdot 9 = 90$"
