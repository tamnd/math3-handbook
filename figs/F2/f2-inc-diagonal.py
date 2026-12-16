"""F2, Chapter 11, fig:inc-diagonal. Two diagonals side by side. Left: Cantor's table, with the sequence f(k) in row k
and the entries f(k)_n; the diagonal entries f(k)_k are marked. Right: the table of formulas, with the formula
chi_m(x) in row m and the sentence chi_m(n-bar) in column n; the diagonal entries chi_m(m-bar) are marked.

The program checks that the two tables do not overlap and that exactly the diagonal cells are marked.
"""

from mhb.figlib import FULL, figure

N = 4
CELL_W, CELL_H = 1.25, 0.62
LEFT_X0, RIGHT_X0, TOP = 1.3, 8.0, 3.35
assert LEFT_X0 + N * CELL_W + 1.2 < RIGHT_X0
assert RIGHT_X0 + N * CELL_W < (FULL - 0.12) * 2.54
MARKED = [(k, k) for k in range(N)]
assert len(set(MARKED)) == N and all(r == s for r, s in MARKED)

ALT = ("Two four by four tables. Left table: rows f(0) to f(3), columns 0 to 3, entries f(k) sub n; the four "
       "diagonal cells f(0)_0, f(1)_1, f(2)_2, f(3)_3 are shaded. Right table: rows chi_0 to chi_3, columns 0 to 3, "
       "entries chi_m applied to the numeral of n; the diagonal cells chi_m applied to the numeral of m are shaded. "
       "Below the right table: diag maps the number of chi_m to the number of chi_m applied to the numeral of m.")

H_IN = 1.75


def table(c, x0, rowname, entry, title):
    for r in range(N):
        y = TOP - (r + 1) * CELL_H
        c.label((x0 - 0.1, y + CELL_H / 2), rowname(r), pos="left", size="scriptsize", gap=0)
        for s in range(N):
            x = x0 + s * CELL_W
            pts = [(x, y), (x + CELL_W, y), (x + CELL_W, y + CELL_H), (x, y + CELL_H)]
            if (r, s) in MARKED:
                c.region(pts, color="accent", k=0.75, edge="accent")
            else:
                c.path(pts, color="light", width=0.4, closed=True)
            c.label((x + CELL_W / 2, y + CELL_H / 2), entry(r, s), pos="center", size="scriptsize")
    for s in range(N):
        c.label((x0 + (s + 0.5) * CELL_W, TOP + 0.05), rf"{s}", pos="above", size="scriptsize", color="muted")
    c.text((x0 + N * CELL_W / 2, TOP - N * CELL_H - 0.3), title, size="scriptsize", color="muted")


@figure("f2-inc-diagonal", size=(FULL, H_IN), alt=ALT)
def diagonal(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    table(c, LEFT_X0, lambda r: rf"f({r})", lambda r, s: rf"f({r})_{s}", "Cantor: sequences")
    table(c, RIGHT_X0, lambda r: rf"\chi_{r}", lambda r, s: rf"\chi_{r}(\bar{{{s}}})", "formulas and numerals")
    c.label((RIGHT_X0 + N * CELL_W / 2, 0.25),
            r"\mathrm{diag}(\ulcorner \chi_m \urcorner) = \ulcorner \chi_m(\bar{m}) \urcorner", pos="center",
            size="scriptsize", color="accent")
