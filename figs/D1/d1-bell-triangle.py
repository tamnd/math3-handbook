"""D1, Chapter 8, fig:ptn-bell-triangle. The Bell triangle with rows 0 to 6.

Each row starts with the last entry of the row above; each further entry is the entry to its left plus the entry
above that one. The first column holds B_0, ..., B_6. The method: the program builds the triangle, checks that its
first column is the row sums of the Stirling numbers of the second kind, that the last entry of row n is B_{n+1},
that each entry is sum_j binom(k, j) B_{n-k+j}, and checks the marked step 37 = 27 + 10.
"""

from math import comb

from mhb.figlib import WIDE, figure, style, tint

N = 6
rows = [[1]]
for _ in range(N):
    new = [rows[-1][-1]]
    for a in rows[-1]:
        new.append(new[-1] + a)
    rows.append(new)

S = [[0] * 10 for _ in range(10)]
S[0][0] = 1
for n in range(1, 10):
    for k in range(1, n + 1):
        S[n][k] = k * S[n - 1][k] + S[n - 1][k - 1]
B = [sum(r) for r in S]
assert [r[0] for r in rows] == B[:N + 1] and [r[-1] for r in rows] == B[1:N + 2]
for n, r in enumerate(rows):
    for k, a in enumerate(r):
        assert a == sum(comb(k, j) * B[n - k + j] for j in range(k + 1))
assert rows[4][3] == rows[4][2] + rows[3][2] == 37

W, H = 0.5, 0.27
ALT = ("A triangle of numbers in rows 0 to 6. Row 0: 1. Row 1: 1, 2. Row 2: 2, 3, 5. Row 3: 5, 7, 10, 15. Row 4: 15, "
       "20, 27, 37, 52. Row 5: 52, 67, 87, 114, 151, 203. Row 6: 203, 255, 322, 409, 523, 674, 877. The first column "
       "1, 1, 2, 5, 15, 52, 203 is shaded: these are the Bell numbers. Arrows show that 37 is 27, to its left, plus 10, "
       "above 27.")


def cell(n, k):
    return (0.45 + k * W + W / 2, -n * H)


@figure("d1-bell-triangle", size=(WIDE, 2.2), alt=ALT)
def bell(c):
    for n, r in enumerate(rows):
        c.label((0.2, -n * H), rf"{n}", pos="center", color="muted", size="small")
        for k, a in enumerate(r):
            x, y = cell(n, k)
            if k == 0:
                c.polygon([(x - W / 2 + 0.03, y - H / 2 + 0.02), (x + W / 2 - 0.03, y - H / 2 + 0.02),
                           (x + W / 2 - 0.03, y + H / 2 - 0.02), (x - W / 2 + 0.03, y + H / 2 - 0.02)],
                          color="accent", width=style.CTRL, fill=tint("accent", 0.8))
            c.label((x, y), rf"{a}", pos="center", size="small")
    c.label((cell(0, 0)[0], H), r"B_n", pos="center", color="accent", size="small")
    left, up, here = cell(4, 2), cell(3, 2), cell(4, 3)
    c.arrow((left[0] + 0.15, left[1]), (here[0] - 0.15, here[1]), color="ink", width=style.CTRL)
    c.arrow((up[0] + 0.12, up[1] - 0.08), (here[0] - 0.1, here[1] + 0.09), color="ink", width=style.CTRL)
