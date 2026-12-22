"""T5, Chapter 2, fig:lcmp-opening. Two squares from four digits: with carries in Q_7 and without in F_7[[t]].

The program finds the digits of the root of x^2 = 8 in Q_7 that starts with 1 and the coefficients of the root of
1 + t over F_7, and it checks the sums, the carries and the results.
"""

from mhb.figlib import FULL, figure

P, N = 7, 4


def root_padic(a, s):
    x = s
    for n in range(1, N):
        x = next(x + d * P ** n for d in range(P) if ((x + d * P ** n) ** 2 - a) % P ** (n + 1) == 0)
    return [x // P ** i % P for i in range(N)]


def sums(a):
    return [sum(a[i] * a[n - i] for i in range(n + 1)) for n in range(N)]


def root_series(target):
    a = [1]
    for n in range(1, N):
        a.append(next(d for d in range(P)
                      if sum((a + [d])[i] * (a + [d])[n - i] for i in range(n + 1)) % P == target[n]))
    return a


A, B = root_padic(8, 1), root_series([1, 1, 0, 0])
assert A == [1, 4, 2, 1] and B == [1, 4, 6, 4]
SA, SB = sums(A), sums(B)
assert SA == [1, 8, 20, 18] and SB == [1, 8, 28, 56]
CARRY, RA = [0], []
for s in SA:
    RA.append((s + CARRY[-1]) % P)
    CARRY.append((s + CARRY[-1]) // P)
RB = [s % P for s in SB]
assert CARRY == [0, 0, 1, 3, 3] and RA == [1, 1, 0, 0] and RB == [1, 1, 0, 0]

ALT = ("Two tables with the columns 0 to 3. Left, for Q_7: digits 1, 4, 2, 1, sums 1, 8, 20, 18, carries 0, 1, 3 "
       "that go one column to the right, results 1, 1, 0, 0. Right, for power series over F_7: digits 1, 4, 6, 4, "
       "sums 1, 8, 28, 56, no carries, results 1, 1, 0, 0.")


@figure("t5-lcmp-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.2, 13.1, -5.3, 0.9)

    def row(x0, y, vals, color="ink", size="small"):
        for i, v in enumerate(vals):
            if v is not None:
                c.label((x0 + 1.25 * i, y), str(v), pos="center", color=color, size=size, gap=0)

    names = ["n", "a_n", "c_n", r"\text{carry}", r"\text{digit}"]
    ys = [0, -1.0, -2.0, -3.1, -4.3]
    for y, name in zip(ys, names):
        c.label((-1.35, y), name, pos="center", size="footnotesize", color="muted" if y == 0 else "ink", gap=0)
    for x0, dig, su, car, res in ((0.3, A, SA, CARRY[:N], RA), (8.6, B, SB, None, RB)):
        row(x0, ys[0], range(N), color="muted", size="footnotesize")
        c.segment((x0 - 0.6, -0.5), (x0 + 4.35, -0.5), color="muted", width=0.5)
        row(x0, ys[1], dig)
        row(x0, ys[2], su)
        c.segment((x0 - 0.6, -3.7), (x0 + 4.35, -3.7), color="ink", width=0.7)
        row(x0, ys[4], res)
        if car:
            row(x0, ys[3], [None] + car[1:], color="accent")
            for i in range(N - 1):
                c.arrow((x0 + 1.25 * i + 0.3, -2.35), (x0 + 1.25 * i + 0.95, -2.8), color="accent", width=0.8)
    c.segment((6.3, 0.4), (6.3, -4.7), color="light", width=0.5)
    c.text((2.2, -5.05), r"(a) $\mathbb{Q}_7$", size="footnotesize", gap=0)
    c.text((10.5, -5.05), r"(b) $\mathbb{F}_7[[t]]$", size="footnotesize", gap=0)
