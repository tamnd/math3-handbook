"""F1, Chapter 4, fig:russell-table. Russell's argument as a table of membership, with its diagonal flipped.

The rows and the columns are five sets s1 to s5. The entry in row i and column j is 1 when s_i is an element of s_j,
and 0 when it is not; so column j lists the elements of s_j. The diagonal (in the accent) says which sets are
elements of themselves. The extra column R is the diagonal with each entry flipped. The method: the program checks
that the column R differs from column j in row j for every j, so R is none of the columns.
"""

from mhb.figlib import figure, style

M = [[0, 1, 1, 0, 1],
     [1, 1, 0, 0, 1],
     [0, 0, 0, 1, 1],
     [1, 0, 1, 1, 0],
     [0, 1, 0, 1, 0]]
N = len(M)
R = [1 - M[i][i] for i in range(N)]
for j in range(N):
    assert R[j] != M[j][j]
    assert any(R[i] != M[i][j] for i in range(N))

ALT = ("A five by five table of zeros and ones, rows and columns labelled s1 to s5, with the diagonal entries "
       "marked. A sixth column R stands apart on the right; it holds the diagonal entries with 0 and 1 exchanged.")

S = 0.36


@figure("f1-russell-table", size=(3.2, 2.1), alt=ALT)
def table(c):
    def cell(i, j):
        return (j * S, -i * S)
    x_r = (N + 0.6) * S
    for i in range(N):
        c.label((-S * 0.75, -i * S), f"s_{{{i + 1}}}", pos="center")
        for j in range(N):
            x, y = cell(i, j)
            if i == j:
                c.region([(x - S / 2 + 0.03, y - S / 2 + 0.03), (x + S / 2 - 0.03, y - S / 2 + 0.03),
                          (x + S / 2 - 0.03, y + S / 2 - 0.03), (x - S / 2 + 0.03, y + S / 2 - 0.03)], k=0.7)
            c.label((x, y), str(M[i][j]), pos="center")
        c.region([(x_r - S / 2 + 0.03, -i * S - S / 2 + 0.03), (x_r + S / 2 - 0.03, -i * S - S / 2 + 0.03),
                  (x_r + S / 2 - 0.03, -i * S + S / 2 - 0.03), (x_r - S / 2 + 0.03, -i * S + S / 2 - 0.03)],
                 k=0.88)
        c.label((x_r, -i * S), str(R[i]), pos="center", color="accent")
    for j in range(N):
        c.label((j * S, S * 0.8), f"s_{{{j + 1}}}", pos="center")
    c.label((x_r, S * 0.8), "R", pos="center", color="accent")
    top, bot = S / 2, -(N - 0.5) * S
    c.segment((-S / 2, top), (-S / 2, bot), color="muted", width=style.CONSTR)
    c.segment((-S / 2, top), ((N - 0.5) * S, top), color="muted", width=style.CONSTR)
    c.segment((x_r - S / 2, top), (x_r - S / 2, bot), color="muted", width=style.CONSTR)
