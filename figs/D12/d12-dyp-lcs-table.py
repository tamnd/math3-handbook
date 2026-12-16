"""D12, Chapter 8, fig:dyp-lcs-table. The table of the longest common subsequence of ALGEBRA and LIBRARY.

The program fills the table c[i][j] of def:dyp-lcs for x = ALGEBRA (rows) and y = LIBRARY (columns), with c = 0 in
row 0 and column 0. It walks back from the corner as alg:dyp-lcs does: a match goes up and left, otherwise the walk
goes up when c[i - 1][j] >= c[i][j - 1] and left otherwise. It checks that c[7][7] = 4, that the walk spells LBRA,
and that no common subsequence has length 5. The cells of the walk are shaded, and the matches are in the accent
colour.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

X, Y = "ALGEBRA", "LIBRARY"
M, N = len(X), len(Y)
C = [[0] * (N + 1) for _ in range(M + 1)]
for i in range(1, M + 1):
    for j in range(1, N + 1):
        C[i][j] = C[i - 1][j - 1] + 1 if X[i - 1] == Y[j - 1] else max(C[i - 1][j], C[i][j - 1])
PATH, MATCH, i, j = [], [], M, N
while i > 0 and j > 0:
    PATH.append((i, j))
    if X[i - 1] == Y[j - 1]:
        MATCH.append((i, j))
        i, j = i - 1, j - 1
    elif C[i - 1][j] >= C[i][j - 1]:
        i -= 1
    else:
        j -= 1
WORD = "".join(X[i - 1] for i, _ in reversed(MATCH))


def sub(w, s):
    it = iter(w)
    return all(ch in it for ch in s)


assert C[M][N] == 4 and WORD == "LBRA"
assert not any(sub(Y, "".join(s)) for s in combinations(X, 5))

ALT = ("A table of 8 rows and 8 columns. The rows are labelled by the empty prefix and the letters A, L, G, E, B, R, A "
       "of ALGEBRA, the columns by the letters L, I, B, R, A, R, Y of LIBRARY. Each cell holds the length of a longest "
       "common subsequence of the two prefixes; the last row reads " + ", ".join(map(str, C[M])) +
       ". A shaded path runs back from the corner, and its matches L, B, R and A are in the accent colour.")

S = 0.42


@figure("d12-dyp-lcs-table", size=(FULL, 2.9), alt=ALT)
def lcs(c):
    on = set(PATH)
    for i in range(M + 1):
        for j in range(N + 1):
            x, y = j * S, -i * S
            fill = "white"
            if (i, j) in MATCH:
                fill = tint("accent", 0.45)
            elif (i, j) in on:
                fill = tint("accent", 0.85)
            c.polygon([(x, y), (x + S, y), (x + S, y - S), (x, y - S)], color="muted", width=0.3, fill=fill)
            c.label((x + S / 2, y - S / 2), str(C[i][j]), pos="center", size="footnotesize")
    for j in range(1, N + 1):
        c.text((j * S + S / 2, 0.02), Y[j - 1], pos="above", size="footnotesize")
    for i in range(1, M + 1):
        c.text((-0.04, -i * S - S / 2), X[i - 1], pos="left", size="footnotesize")
    c.text(((N + 1) * S + 0.3, -2.0 * S), "x = ALGEBRA", pos="right", size="footnotesize")
    c.text(((N + 1) * S + 0.3, -3.0 * S), "y = LIBRARY", pos="right", size="footnotesize")
    c.text(((N + 1) * S + 0.3, -4.0 * S), "LCS: " + WORD, pos="right", size="footnotesize", color="accent")
