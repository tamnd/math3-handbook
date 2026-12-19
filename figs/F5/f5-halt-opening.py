"""F5, Chapter 6, fig:halt-opening. The halting table for twelve numbers, its diagonal, and the row of D.

The rows and the columns are the numbers 0, 1, 2, 22, 24, 30, 56, 68, 2268, 2832, 3566, 4847. Their programs are
empty, halt, inc(0), dec(0, 1), dec(1, 0) inc(0), dec(0, 1) halt, dec(1, 1), dec(1, 1) halt, dec(1, 1) dec(1, 1),
dec(1, 2) dec(1, 1), dec(1, 0) dec(0, 2), and dec(1, 0) dec(0, 2) halt. The program decides each cell by running
P_e on x until it halts or meets a configuration twice (f5halt.halts), and checks that the row of D differs from
every row at the diagonal.
"""

from f5halt import halts, program_of

from mhb.figlib import FULL, figure, tint

S = [0, 1, 2, 22, 24, 30, 56, 68, 2268, 2832, 3566, 4847]
H = [[halts(program_of(e), x) for x in S] for e in S]
D = [not H[i][i] for i in range(len(S))]
assert all(D[i] != H[i][i] for i in range(len(S)))
assert [S[i] for i in range(len(S)) if D[i]] == [22, 30, 3566, 4847]

ALT = ("A grid of 12 rows and 12 columns, both labelled 0, 1, 2, 22, 24, 30, 56, 68, 2268, 2832, 3566, 4847. Filled "
       "cells mark halting runs: rows 0, 1, 2 and 24 are full, rows 22 and 30 are empty, rows 56 and 68 are empty in "
       "column 0, rows 2268 and 2832 are empty in columns 0 and 1, rows 3566 and 4847 are filled in column 0 only. "
       "The diagonal cells are framed. Below, a row D is filled exactly where the diagonal is empty: at 22, 30, 3566 "
       "and 4847.")

CW, RH = 0.4, 0.2


def square(i, j, y0=0.0):
    x, y = 0.55 + CW * j, y0 - RH * i
    return [(x, y), (x + CW, y), (x + CW, y - RH), (x, y - RH)]


def cell(c, i, j, fill, y0=0.0):
    c.path(square(i, j, y0), closed=True, color="light", width=0.4, fill=tint("accent", 0.55) if fill else "white")


@figure("f5-halt-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    n = len(S)
    c.view(-0.2, 0.55 + CW * n + 0.05, -RH * (n + 1.9), 0.5)
    c.label((0.55 + CW * n / 2, 0.36), "x", pos="center", size="footnotesize")
    c.label((0.08, -RH * n / 2), "e", pos="center", size="footnotesize")
    for j, x in enumerate(S):
        c.label((0.55 + CW * (j + 0.5), 0.0), str(x), pos="above", size="scriptsize", gap=1.5)
    for i, e in enumerate(S):
        c.label((0.55, -RH * (i + 0.5)), str(e), pos="left", size="scriptsize", gap=1.5)
        for j in range(n):
            cell(c, i, j, H[i][j])
    for i in range(n):         # the frames last, so that no cell covers them
        c.path(square(i, i), closed=True, color="accent", width=1.0)
    y0 = -RH * (n + 0.8)
    c.label((0.55, y0 - RH / 2), "D", pos="left", size="footnotesize", color="accent", gap=1.5)
    for j in range(n):
        cell(c, 0, j, D[j], y0=y0)
        c.path(square(0, j, y0), closed=True, color="accent", width=1.0)
