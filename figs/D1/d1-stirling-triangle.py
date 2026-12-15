"""D1, Chapter 8, fig:ptn-stirling-triangle. The Stirling numbers S(n, k) of the second kind for n <= 7.

The entry S(6, 3) = 90 is marked with the two entries it comes from, 3 S(5, 3) + S(5, 2) = 3 * 25 + 15. The method:
the program computes the table by the recurrence, checks it against a count of the set partitions of [n] for n <= 7
and against the formula of Chapter 5 with signs, and checks the marked entries.
"""

from math import comb, factorial

from mhb.figlib import WIDE, figure, style, tint


def set_partitions(n):
    if n == 0:
        return [[]]
    out = []
    for q in set_partitions(n - 1):
        for i in range(len(q)):
            out.append(q[:i] + [q[i] + [n]] + q[i + 1:])
        out.append(q + [[n]])
    return out


N = 7
S = [[0] * (N + 1) for _ in range(N + 1)]
S[0][0] = 1
for n in range(1, N + 1):
    for k in range(1, n + 1):
        S[n][k] = k * S[n - 1][k] + S[n - 1][k - 1]
for n in range(N + 1):
    blocks = [len(q) for q in set_partitions(n)]
    for k in range(n + 1):
        assert S[n][k] == blocks.count(k)
        assert S[n][k] * factorial(k) == sum((-1) ** j * comb(k, j) * (k - j) ** n for j in range(k + 1))
assert (S[6][3], S[5][3], S[5][2]) == (90, 25, 15) and S[6][3] == 3 * S[5][3] + S[5][2]

W, H = 0.5, 0.27
ALT = ("A triangle of numbers with rows n = 0 to 7 and columns k = 0 to 7. Row 0: 1. Row 1: 0, 1. Row 2: 0, 1, 1. "
       "Row 3: 0, 1, 3, 1. Row 4: 0, 1, 7, 6, 1. Row 5: 0, 1, 15, 25, 10, 1. Row 6: 0, 1, 31, 90, 65, 15, 1. Row 7: "
       "0, 1, 63, 301, 350, 140, 21, 1. The entry 90 is shaded, and arrows come to it from 25 above it, marked times "
       "3, and from 15 above and to the left.")


def cell(n, k):
    return (0.45 + k * W + W / 2, -n * H)


@figure("d1-stirling-triangle", size=(WIDE, 2.5), alt=ALT)
def triangle(c):
    for k in range(N + 1):
        c.label((cell(0, k)[0], H), rf"{k}", pos="center", color="muted", size="small")
    c.label((0.2, H), "n \\backslash k", pos="center", color="muted", size="scriptsize")
    for n in range(N + 1):
        c.label((0.2, -n * H), rf"{n}", pos="center", color="muted", size="small")
        for k in range(n + 1):
            x, y = cell(n, k)
            if (n, k) in ((6, 3), (5, 3), (5, 2)):
                k_ = 0.75 if (n, k) == (6, 3) else 0.88
                c.polygon([(x - W / 2 + 0.03, y - H / 2 + 0.02), (x + W / 2 - 0.03, y - H / 2 + 0.02),
                           (x + W / 2 - 0.03, y + H / 2 - 0.02), (x - W / 2 + 0.03, y + H / 2 - 0.02)],
                          color="accent", width=style.CTRL, fill=tint("accent", k_))
            c.label((x, y), rf"{S[n][k]}", pos="center", size="small")
    a, b, t = cell(5, 3), cell(5, 2), cell(6, 3)
    c.arrow((a[0] + 0.2, a[1] - 0.06), (t[0] + 0.2, t[1] + 0.06), color="accent", width=style.VECTOR)
    c.label((a[0] + 0.22, (a[1] + t[1]) / 2), r"\times 3", pos="right", color="accent", size="scriptsize")
    c.arrow((b[0] + 0.12, b[1] - 0.09), (t[0] - 0.16, t[1] + 0.07), color="accent", width=style.VECTOR)
