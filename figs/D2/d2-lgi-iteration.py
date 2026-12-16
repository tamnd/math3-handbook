"""D2, Chapter 12, fig:lgi-iteration. The coefficients of the iterates of T = x/(1 - T).

The method: the program runs T_1 = x and T_(j+1) = x phi(T_j) with phi(w) = 1/(1 - w), in exact integer arithmetic
on series cut at x^8, for j up to 7. It checks that the coefficients of x^1, ..., x^j of T_j are the Catalan numbers
C_0, ..., C_(j-1), and that the coefficient of x^(j+1) is not C_j, so that each step fixes exactly one more
coefficient. The table shows T_1, ..., T_7 and the solution; an entry equal to the coefficient of the solution is
coloured, the others are ink.
"""

from math import comb

from mhb.figlib import FULL, figure, style

N = 8


def mul(a, b):
    out = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(N + 1 - i):
                out[i + j] += x * b[j]
    return out


def phi(t):
    out = [1] + [0] * N
    p = [1] + [0] * N
    for _ in range(N):
        p = mul(p, t)
        out = [x + y for x, y in zip(out, p)]
    return out


CAT = [comb(2 * n, n) // (n + 1) for n in range(N)]
SOL0 = [0] + CAT
ROWS = []
t = [0, 1] + [0] * (N - 1)
for j in range(1, 8):
    ROWS.append(t)
    assert t[1:j + 1] == CAT[:j]
    assert t[j + 1] != CAT[j] and all(x <= y for x, y in zip(t[1:], SOL0[1:]))
    t = [0] + phi(t)[:N]
SOL = [0] + CAT

ALT = ("A table with eight columns for the powers x to x to the 8 and eight rows, T_1 to T_7 and T. The last row is 1, 1, "
       "2, 5, 14, 42, 132, 429. In row T_j the first j entries are coloured and agree with the last row; the entries "
       "after them are smaller, for example row T_3 is 1, 1, 2, 4, 8, 16, 32, 64.")


@figure("d2-lgi-iteration", size=(FULL * 0.85, 2.2), alt=ALT)
def iteration(c):
    dx, dy = 0.5, 0.26
    for n in range(1, N + 1):
        c.label((n * dx, 0.3), f"x^{{{n}}}", pos="center", size="footnotesize")
    c.segment((0.25, 0.15), (N * dx + 0.25, 0.15), color="muted", width=style.CTRL)
    for j, row in enumerate(ROWS + [SOL]):
        y = -(j + 0.3) * dy
        name = f"T_{{{j + 1}}}" if j < 7 else "T"
        c.label((-0.05, y), name, pos="center", size="footnotesize")
        for n in range(1, N + 1):
            col = "series1" if row[n] == SOL[n] else "ink"
            c.label((n * dx, y), str(row[n]), pos="center", size="footnotesize", color=col)
    c.segment((0.25, -7.8 * dy), (N * dx + 0.25, -7.8 * dy), color="muted", width=style.CTRL)
