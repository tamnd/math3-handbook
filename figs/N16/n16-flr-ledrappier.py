"""N16, Chapter 12, fig:flr-ledrappier. A square of side 64 in a point, with a triangle of side 16.

The rule, fixed before the run: SplitMix64 with the seed 12, the number of the chapter. The top bits of the first 64
numbers are the row 0, and the next 63 bits are the ends of the rows 1 to 63. The triangle has its corner at the place
(16, 16), also fixed before the run. The program asserts that the sum at the corners of each triangle of a side 2^n is
even, at each place.
"""

from mhb.figlib import FULL, figure, tint

MASK = (1 << 64) - 1
N, SIDE, AT = 64, 16, (16, 16)


def splitmix(seed):
    s = seed
    while True:
        s = (s + 0x9E3779B97F4A7C15) & MASK
        z = s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        yield z ^ (z >> 31)


g = splitmix(12)
X = [[next(g) >> 63 for _ in range(N)]]
for j in range(1, N):
    below = X[-1]
    X.append([below[i] ^ below[i + 1] for i in range(N - 1)] + [next(g) >> 63])
for e in range(6):
    s = 2**e
    assert all((X[j][i] + X[j][i + s] + X[j + s][i]) % 2 == 0 for i in range(N - s) for j in range(N - s))
CORNERS = [AT, (AT[0] + SIDE, AT[1]), (AT[0], AT[1] + SIDE)]
assert sum(X[j][i] for i, j in CORNERS) % 2 == 0


def runs(row):
    """The maximal runs [i, k) of ones in a row."""
    out, i = [], 0
    while i < len(row):
        if row[i]:
            k = i
            while k < len(row) and row[k]:
                k += 1
            out.append((i, k))
            i = k
        else:
            i += 1
    return out


ALT = ("A square of 64 by 64 cells, light and dark. Many light triangles of different sizes, with a horizontal side "
       "at the bottom and a right angle, lie between the dark cells. Three framed cells are the corners of a right "
       "triangle with two sides of 16 cells, and lines join them.")


@figure("n16-flr-ledrappier", size=(FULL * 0.66, 3.4), alt=ALT)
def ledrappier(s):
    for j in range(N):
        for i, k in runs(X[j]):
            s.region([(i, j), (k, j), (k, j + 1), (i, j + 1)], color="muted", k=0.3)
    s.polygon([(0, 0), (N, 0), (N, N), (0, N)], width=0.5)
    s.polygon([(i + 0.5, j + 0.5) for i, j in CORNERS], color="accent", width=1.4)
    for i, j in CORNERS:
        s.polygon([(i - 0.3, j - 0.3), (i + 1.3, j - 0.3), (i + 1.3, j + 1.3), (i - 0.3, j + 1.3)], color="accent",
                  width=1.4)
