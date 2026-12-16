"""D12, Chapter 8, fig:dyp-alignment. Two optimal alignments of LOGARITHM and ALGORITHM, with the cost of each column.

The program fills the table of the edit distance (def:dyp-edit-distance) with unit costs, checks that the distance
is 3, and lists all optimal alignments by walking back through the table along every step that attains the minimum.
It checks that there are exactly two, the one with three substitutions and the one with a gap in each word, and that
the costs of the columns sum to 3 in each. A column of cost 1 is in the accent colour.
"""

from mhb.figlib import FULL, figure, style, tint

X, Y = "LOGARITHM", "ALGORITHM"
M, N = len(X), len(Y)
D = [[0] * (N + 1) for _ in range(M + 1)]
for i in range(M + 1):
    D[i][0] = i
for j in range(N + 1):
    D[0][j] = j
for i in range(1, M + 1):
    for j in range(1, N + 1):
        D[i][j] = min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (X[i - 1] != Y[j - 1]))


def alignments(i, j):
    if i == 0 and j == 0:
        return [("", "")]
    out = []
    if i > 0 and j > 0 and D[i][j] == D[i - 1][j - 1] + (X[i - 1] != Y[j - 1]):
        out += [(a + X[i - 1], b + Y[j - 1]) for a, b in alignments(i - 1, j - 1)]
    if i > 0 and D[i][j] == D[i - 1][j] + 1:
        out += [(a + X[i - 1], b + "-") for a, b in alignments(i - 1, j)]
    if j > 0 and D[i][j] == D[i][j - 1] + 1:
        out += [(a + "-", b + Y[j - 1]) for a, b in alignments(i, j - 1)]
    return out


ALIGN = alignments(M, N)
assert D[M][N] == 3 and ALIGN == [("LOGARITHM", "ALGORITHM"), ("-LOGARITHM", "AL-GORITHM")]
COST = [[int(a != b) for a, b in zip(*al)] for al in ALIGN]
assert all(sum(cs) == 3 for cs in COST)

ALT = ("Two alignments side by side, each as two rows of letter boxes with a row of costs below. The first "
       "aligns LOGARITHM with ALGORITHM letter by letter; the first, second and fourth columns cost 1 and the rest 0. "
       "The second aligns a gap and LOGARITHM with AL, a gap and GORITHM; the first, third and fifth columns cost 1. "
       "Each alignment costs 3, and the columns of cost 1 are in the accent colour.")

S = 0.42


@figure("d12-dyp-alignment", size=(FULL, 1.9), alt=ALT)
def alignment(c):
    for k, ((a, b), cs) in enumerate(zip(ALIGN, COST)):
        x0 = k * 12 * S
        for col, (p, q) in enumerate(zip(a, b)):
            hot = cs[col] == 1
            for row, ch in enumerate((p, q)):
                x, y = x0 + col * S, -row * S
                c.polygon([(x, y), (x + S, y), (x + S, y - S), (x, y - S)], color="muted", width=0.3,
                          fill=tint("accent", 0.6) if hot else "white")
                c.text((x + S / 2, y - S / 2), "" if ch == "-" else ch, pos="center", size="footnotesize")
                if ch == "-":
                    c.segment((x + 0.3 * S, y - S / 2), (x + 0.7 * S, y - S / 2), color="ink", width=style.CTRL)
            c.label((x0 + col * S + S / 2, -2 * S - 0.12), str(cs[col]), pos="center", size="scriptsize",
                    color="accent" if hot else "muted")
        c.text((x0 + len(a) * S / 2, -2 * S - 0.28), f"cost {sum(cs)}", pos="below", size="footnotesize")
