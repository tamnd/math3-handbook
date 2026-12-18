"""A5, Chapter 6, fig:ftgt-artin. The linear system in the proof of Artin's theorem.

H = {sigma_1, ..., sigma_n} is a group of automorphisms of L with fixed field F = L^H. If w_1, ..., w_{n+1} are
elements of L, the system sum_j sigma_i(w_j) x_j = 0 (i = 1, ..., n) has n equations and n + 1 unknowns, so it has
a solution x != 0 in L. Drawn for n = 3. The program checks the shape and that a 3 by 4 system over Q with random
entries has a nonzero kernel, by a determinant identity: the vector of signed 3 by 3 minors solves it.
"""

import random

from mhb.figlib import figure

N = 3


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


rng = random.Random(6)
A = [[rng.randint(-5, 5) for _ in range(N + 1)] for _ in range(N)]
x = [(-1) ** j * det3([[row[k] for k in range(N + 1) if k != j] for row in A]) for j in range(N + 1)]
assert all(sum(row[j] * x[j] for j in range(N + 1)) == 0 for row in A)

ALT = ("A grid of 3 rows and 4 columns. The rows are labelled sigma 1, sigma 2, sigma 3 and the columns w 1 to "
       "w 4; the cell in row i and column j holds sigma i of w j. To its right a column of four unknowns x 1 to "
       "x 4, then an equals sign and a column of three zeros. Below: 3 equations, 4 unknowns, so there is a "
       "solution that is not zero.")


@figure("a5-ftgt-artin", size=(4.3, 1.9), alt=ALT)
def system(c):
    w, h = 0.78, 0.42
    for i in range(N):
        for j in range(N + 1):
            x0, y0 = j * w, -(i + 1) * h
            c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.03, color="muted", width=0.5)
            c.label((x0 + w / 2, y0 + h / 2), rf"\sigma_{i + 1}(w_{j + 1})", pos="center", size="footnotesize")
        c.label((-0.05, -(i + 0.5) * h), rf"\sigma_{i + 1}", pos="left", size="footnotesize", color="accent")
    for j in range(N + 1):
        c.label((j * w + w / 2, 0.02), rf"w_{j + 1}", pos="above", size="footnotesize", color="accent")
    xc = (N + 1) * w + 0.35
    for j in range(N + 1):
        c.label((xc, -(j + 0.5) * h * N / (N + 1)), rf"x_{j + 1}", pos="center", size="footnotesize")
    c.label((xc + 0.38, -N * h / 2), "=", pos="center")
    for i in range(N):
        c.label((xc + 0.72, -(i + 0.5) * h), "0", pos="center", size="footnotesize")
    for x0 in (xc - 0.17, xc + 0.6):
        x1, e = x0 + 0.25, 0.05
        c.polyline([(x0 + e, 0.0), (x0, 0.0), (x0, -N * h), (x0 + e, -N * h)], color="ink", width=0.5)
        c.polyline([(x1 - e, 0.0), (x1, 0.0), (x1, -N * h), (x1 - e, -N * h)], color="ink", width=0.5)
    c.text(((N + 1) * w / 2 + 0.4, -N * h - 0.2), "3 equations, 4 unknowns: a solution $x \\neq 0$",
           pos="below", size="footnotesize")
