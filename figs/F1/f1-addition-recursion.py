"""F1, Chapter 11, fig:addition-recursion. The table of m + n for m, n = 0, ..., 4, filled by the recursion.

The column n = 0 holds m + 0 = m. Each arrow to the right is one step of the rule m + s(n) = s(m + n): the next cell
is the successor of the cell before it. The cells of the computation 3 + 2 are in the accent. The method: the
program defines addition only by the two equations of the text, with the successor as the one operation, and checks
that the table agrees with the sums that you know.
"""

from mhb.figlib import figure, style

N = 5


def s(n):
    return n + 1


def add(m, n):
    """m + 0 = m and m + s(k) = s(m + k)."""
    return m if n == 0 else s(add(m, n - 1))


T = [[add(m, n) for n in range(N)] for m in range(N)]
assert all(T[m][n] == m + n for m in range(N) for n in range(N))
PATH = [(3, 0), (3, 1), (3, 2)]
assert T[3][2] == 5

ALT = ("A table with rows m = 0 to 4 and columns n = 0 to 4; the cell in row m and column n holds m + n. The first "
       "column is shaded and holds 0, 1, 2, 3, 4. Small arrows marked s lead from each cell to the cell on its "
       "right. In row 3 the cells 3, 4 and 5 of the columns 0, 1 and 2 are in colour.")

W, H = 0.62, 0.36


def at(m, n):
    return (0.6 + n * W, -m * H)


@figure("f1-addition-recursion", size=(3.2, 2.15), alt=ALT)
def table(c):
    for n in range(N):
        c.label((at(0, n)[0], H * 0.9), str(n), pos="center", size="footnotesize", color="muted")
    c.label((0.6 + (N - 1) * W / 2, H * 1.6), "n", pos="center", size="footnotesize")
    for m in range(N):
        c.label((0.15, -m * H), str(m), pos="center", size="footnotesize", color="muted")
    c.label((-0.2, -(N - 1) * H / 2), "m", pos="center", size="footnotesize")
    x0, x1 = at(0, 0)[0] - W / 2 + 0.06, at(0, 0)[0] + W / 2 - 0.12
    c.region([(x0, H / 2), (x1, H / 2), (x1, -(N - 1) * H - H / 2), (x0, -(N - 1) * H - H / 2)], color="muted",
             k=0.85)
    for m in range(N):
        for n in range(N):
            hot = (m, n) in PATH
            c.label(at(m, n), str(T[m][n]), pos="center", color="accent" if hot else "ink")
            if n < N - 1:
                p, q = at(m, n), at(m, n + 1)
                col = "accent" if hot and (m, n + 1) in PATH else "muted"
                c.arrow((p[0] + 0.13, p[1]), (q[0] - 0.13, q[1]), color=col, width=style.CTRL)
    c.label(((at(0, 0)[0] + at(0, 1)[0]) / 2, 0.0), "s", pos="above", size="scriptsize", color="muted", gap=1.5)
