"""A4, Chapter 9, fig:snf-opening. The matrix A = [[4, 2, 6], [4, 2, 7], [4, 8, 3]] reduced to diag(1, 2, 12).

The program runs the reduction of alg:snf-smith (a least entry to the corner, division with remainder in its row and
column, a row added when the corner does not divide the rest) and keeps the matrix after each corner is finished. It
checks that the frames are A, the matrix with its first row and column cleared, the matrix with its second row and
column cleared, and diag(1, 2, 12), and that 1 * 2 * 12 = |det A| = 24.
"""

from mhb.figlib import FULL, figure

A = [[4, 2, 6], [4, 2, 7], [4, 8, 3]]


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def frames(a):
    d = [r[:] for r in a]
    n, k = len(d), len(d[0])
    out = [[r[:] for r in d]]
    for t in range(min(n, k)):
        while True:
            nz = [(abs(d[i][j]), i, j) for i in range(t, n) for j in range(t, k) if d[i][j] != 0]
            if not nz:
                return out
            _, i, j = min(nz)
            d[t], d[i] = d[i], d[t]
            for r in d:
                r[t], r[j] = r[j], r[t]
            clear = True
            for i in range(t + 1, n):
                q = d[i][t] // d[t][t]
                d[i] = [x - q * y for x, y in zip(d[i], d[t])]
                clear = clear and d[i][t] == 0
            for j in range(t + 1, k):
                q = d[t][j] // d[t][t]
                for r in d:
                    r[j] -= q * r[t]
                clear = clear and d[t][j] == 0
            if not clear:
                continue
            bad = [(i, j) for i in range(t + 1, n) for j in range(t + 1, k) if d[i][j] % d[t][t]]
            if bad:
                d[t] = [x + y for x, y in zip(d[t], d[bad[0][0]])]
                continue
            if d[t][t] < 0:
                d[t] = [-x for x in d[t]]
            break
        out.append([r[:] for r in d])
    return out


F = frames(A)
assert F == [A, [[1, 0, 0], [0, 0, -2], [0, -12, 42]], [[1, 0, 0], [0, 2, 0], [0, 0, -12]],
             [[1, 0, 0], [0, 2, 0], [0, 0, 12]]]
assert abs(det3(A)) == 1 * 2 * 12 == 24

ALT = ("Four 3 by 3 matrices in a row, joined by arrows. The first is A with rows 4, 2, 6; 4, 2, 7; 4, 8, 3. The "
       "second has rows 1, 0, 0; 0, 0, -2; 0, -12, 42. The third has rows 1, 0, 0; 0, 2, 0; 0, 0, -12. The last is the "
       "diagonal matrix with 1, 2 and 12 on the diagonal, which are shaded.")

S = 0.34


def matrix(c, m, x0, y0, shade=()):
    for i in range(3):
        for j in range(3):
            x, y = x0 + j * S, y0 - (i + 1) * S
            if (i, j) in shade:
                c.region([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="accent")
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4)
            c.label((x + S / 2, y + S / 2), str(m[i][j]), pos="center", size="footnotesize", gap=0)


@figure("a4-snf-opening", size=(FULL, 1.25), alt=ALT)
def opening(c):
    step = 3 * S + 0.42
    for n, m in enumerate(F):
        x0 = n * step
        matrix(c, m, x0, 0.5, shade=[(0, 0), (1, 1), (2, 2)] if n == len(F) - 1 else ())
        if n + 1 < len(F):
            c.arrow((x0 + 3 * S + 0.07, 0.5 - 1.5 * S), (x0 + step - 0.07, 0.5 - 1.5 * S), color="muted", width=0.6)
    c.label((1.5 * S, 0.55), "A", pos="above", size="footnotesize")
