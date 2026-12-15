"""S20, front matter, fig:s20-front-sums (01-s20-how-to-use.md).

(a) The sum 1 + 2 + 3 + 4 + 5 as a staircase of dots, and a second copy turned round, which together fill a
rectangle of 5 rows and 6 columns: twice the sum is 5 * 6 = 30. (b) A unit square cut in half, the rest in half
again, and so on. The pieces 1/2, 1/4, 1/8, ... never leave the square, and the part left over halves each time.
"""
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 5
stairs = [(c, N - r) for r in range(1, N + 1) for c in range(1, r + 1)]          # row r has r dots
copy = [(c, N - r) for r in range(1, N + 1) for c in range(r + 1, N + 2)]       # the copy fills the rest
assert len(stairs) == N * (N + 1) // 2 == 15 and len(copy) == 15
assert set(stairs) | set(copy) == {(c, y) for c in range(1, N + 2) for y in range(N)}

# The halving square: side 4. Cut the remaining rectangle in half, across its longer side, again and again.
S = 4.0
pieces, rest = [], (0.0, 0.0, S, S)          # (x0, y0, x1, y1)
for k in range(1, 8):
    x0, y0, x1, y1 = rest
    if x1 - x0 >= y1 - y0:                       # cut the width
        m = (x0 + x1) / 2
        pieces.append((x0, y0, m, y1))
        rest = (m, y0, x1, y1)
    else:                                        # cut the height
        m = (y0 + y1) / 2
        pieces.append((x0, m, x1, y1))
        rest = (x0, y0, x1, m)
areas = [Fraction((p[2] - p[0]) * (p[3] - p[1])).limit_denominator(1000) / Fraction(16) for p in pieces]
assert areas == [Fraction(1, 2 ** k) for k in range(1, 8)]
assert sum(areas) == 1 - Fraction(1, 2 ** 7)


@figure("s20-front-sums", size=(FULL, 2.3), panels=2, share=False, alt="Left: a staircase of 15 dark dots in five rows with 1, 2, 3, 4 and 5 dots, and 15 open dots that fill the rest of a rectangle of 5 rows and 6 columns. Right: a square cut into a half, a quarter, an eighth, a sixteenth and smaller pieces, each piece half of the one before; a tiny corner is left over.")
def sums(a, b):
    a.region([(0.5, -0.5), (6.5, -0.5), (6.5, 4.5), (0.5, 4.5)], color="muted", k=0.92, edge="muted")
    for p in stairs:
        a.point(p, color="accent", r=3.2)
    for p in copy:
        a.point(p, color="muted", hollow=True, r=3.2)
    for r in range(1, N + 1):
        a.label((0.2, N - r), str(r), pos="left", size="small", color="accent")
    a.brace((0.5, 4.75), (6.5, 4.75), "6", size="small")
    a.caption = "$2(1 + 2 + 3 + 4 + 5) = 5 \\cdot 6$"
    labels = ["\\tfrac12", "\\tfrac14", "\\tfrac18", "\\tfrac1{16}", "", "", ""]
    for i, (x0, y0, x1, y1) in enumerate(pieces):
        b.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.85 - 0.09 * i, edge="ink")
        if labels[i]:
            b.label(((x0 + x1) / 2, (y0 + y1) / 2), labels[i], pos="center", size="small")
    b.path([(0, 0), (S, 0), (S, S), (0, S)], color="ink", closed=True)
    b.caption = "$\\tfrac12 + \\tfrac14 + \\tfrac18 + \\dots = 1$"
