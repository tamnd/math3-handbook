"""A4, Chapter 9, fig:snf-bezout-step. One Bezout step (lem:snf-bezout-step) on the column (4, 6) over Z.

Here g = 2 = (-1) * 4 + 1 * 6, so s = -1, t = 1, and U = [[s, t], [-b/g, a/g]] = [[-1, 1], [-3, 2]]. The program
checks det U = 1 and U (4, 6) = (2, 0). On the right it marks the multiples of 4 and of 6 from -12 to 12, and checks
that the sums 4s + 6t with |s|, |t| <= 6 that fall in the window are exactly the even numbers there.
"""

from mhb.figlib import FULL, figure

a, b = 4, 6
s, t, g = -1, 1, 2
assert s * a + t * b == g
U = [[s, t], [-b // g, a // g]]
assert U == [[-1, 1], [-3, 2]]
assert U[0][0] * U[1][1] - U[0][1] * U[1][0] == 1
assert [U[0][0] * a + U[0][1] * b, U[1][0] * a + U[1][1] * b] == [2, 0]
LO, HI = -12, 12
SUMS = {4 * i + 6 * j for i in range(-6, 7) for j in range(-6, 7)}
assert {n for n in SUMS if LO <= n <= HI} == {n for n in range(LO, HI + 1) if n % 2 == 0}

ALT = ("Left: the matrix U with rows -1, 1 and -3, 2 times the column 4, 6 equals the column 2, 0. Right: three number "
       "lines from -12 to 12. The top line marks the multiples of 4, the middle line the multiples of 6, and the "
       "bottom line, labelled 4s + 6t, marks every even number.")

S = 0.3


def cells(c, col, x0, y0, shade=()):
    for i, row in enumerate(col):
        for j, v in enumerate(row):
            x, y = x0 + j * S, y0 - (i + 1) * S
            if (i, j) in shade:
                c.region([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="accent")
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4)
            c.label((x + S / 2, y + S / 2), str(v), pos="center", size="footnotesize", gap=0)


@figure("a4-snf-bezout-step", size=(FULL * 0.9, 1.3), panels=2, share=False, ratios=(1, 2), alt=ALT)
def bezout(left, right):
    cells(left, U, 0.0, 0.3)
    cells(left, [[a], [b]], 2 * S + 0.12, 0.3)
    left.label((3 * S + 0.25, 0.3 - S), "=", pos="center", gap=0)
    cells(left, [[2], [0]], 3 * S + 0.38, 0.3, shade=[(0, 0)])
    left.label((S, 0.35), "U", pos="above", size="footnotesize")
    rows = [(4, "4\\mathbb{Z}", "muted"), (6, "6\\mathbb{Z}", "muted"), (2, "4s + 6t", "accent")]
    k = 0.1
    for r, (m, name, col) in enumerate(rows):
        y = -0.5 * r
        right.segment((LO * k - 0.1, y), (HI * k + 0.1, y), color="muted", width=0.4)
        for n in range(LO, HI + 1):
            if n % m == 0:
                right.point((n * k, y), color=col, r=1.6)
        right.label((HI * k + 0.15, y), name, pos="right", size="footnotesize")
    for n in (-12, -6, 0, 6, 12):
        right.label((n * k, -1.0), str(n), pos="below", size="scriptsize")
