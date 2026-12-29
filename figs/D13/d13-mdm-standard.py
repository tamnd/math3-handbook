"""D13, Chapter 10, fig:mdm-standard. The shapes of A = (I_r | D) and of A* = (-D^T | I_{n-r}), for r = 3 and
n = 7, with the columns of the base B first. Checked: the blocks have the sizes r x r, r x (n - r), (n - r) x r and
(n - r) x (n - r), and the product A (A*)^T = -D + D is zero for one sample D over the integers."""

from mhb.figlib import figure

R, N = 3, 7
S = N - R
D = [[1, 0, 2, 1], [0, 1, 1, 3], [2, 1, 0, 1]]
A = [[1 if i == j else 0 for j in range(R)] + D[i] for i in range(R)]
AS = [[-D[j][i] for j in range(R)] + [1 if i == k else 0 for k in range(S)] for i in range(S)]
assert all(len(row) == N for row in A + AS) and len(A) == R and len(AS) == S
assert all(sum(A[i][e] * AS[k][e] for e in range(N)) == 0 for i in range(R) for k in range(S))

ALT = ("Two block matrices with the same seven columns. Left: three rows; a tinted 3 by 3 block marked I_r and a 3 by 4 "
       "block marked D. A brace over the first three columns is marked B, a brace over the other four is marked "
       "E minus B. Right: four rows; a 4 by 3 block marked minus D transpose and a tinted 4 by 4 block marked "
       "I_(n-r), under braces with the same marks. Braces at the side mark the r rows and the n minus r rows.")

U = 0.42


def block(c, x0, y0, w, h, text, tint):
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
    if tint:
        c.region(pts, color="accent", edge="ink", width=0.8)
    else:
        c.polygon(pts, color="ink", width=0.8)
    c.label((x0 + w / 2, y0 + h / 2), text, pos="center")


@figure("d13-mdm-standard", size=(4.6, 1.9), panels=2, aspect="equal", alt=ALT)
def standard(left, right):
    for c, rows, first, second, tint_first, rlabel in (
            (left, R, r"I_r", r"D", True, r"r"),
            (right, S, r"-D^{\mathsf{T}}", r"I_{n-r}", False, r"n-r")):
        h = rows * U
        block(c, 0, 0, R * U, h, first, tint_first)
        block(c, R * U, 0, S * U, h, second, not tint_first)
        c.brace((0, h + 0.08), (R * U, h + 0.08), label=r"B")
        c.brace((R * U, h + 0.08), (N * U, h + 0.08), label=r"E \setminus B")
        c.brace((-0.08, 0), (-0.08, h), label=rlabel)
        c.view(-0.75, N * U + 0.1, -0.15, S * U + 0.55)
    left.caption = r"$A = (I_r \mid D)$"
    right.caption = r"$A^{*} = (-D^{\mathsf{T}} \mid I_{n-r})$"
