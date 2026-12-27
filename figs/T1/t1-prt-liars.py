"""T1, Chapter 11, fig:prt-liars. The share of strong liars among the bases, for the odd composite n < 2000.

For each odd composite n < 2000 the program counts the bases 1 <= a <= n - 1 to which n is a strong pseudoprime (the
strong liars) and plots the count divided by n - 1. It checks that every share is at most 1/4, that n = 9 reaches
1/4 exactly (the liars 1 and 8), that three quarters of them have a share below 1/100, and that 1891 = 31 · 61
comes next with 5/21. The Carmichael numbers 561, 1105, 1729
are marked, and so are 9, 703 and 1891.
"""

from mhb.figlib import FULL, figure


def strong(n, a):
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    x = pow(a, d, n)
    if x in (1, n - 1):
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


def composite(n):
    return any(n % p == 0 for p in range(3, int(n ** 0.5) + 1, 2))


DATA = []
for n in range(9, 2000, 2):
    if composite(n):
        DATA.append((n, sum(strong(n, a) for a in range(1, n)) / (n - 1)))
assert all(f <= 0.25 for _, f in DATA)
assert dict(DATA)[9] == 0.25
assert sum(f < 0.01 for _, f in DATA) > 0.75 * len(DATA)
assert max(f for n, f in DATA if n > 9) == dict(DATA)[1891] == 5 / 21
CARM = [561, 1105, 1729]

ALT = ("A scatter plot of the share of strong liars against n for the odd composite n below 2000. A dashed line at "
       "one quarter bounds all the points. The point n = 9 touches the line, and the points 703 and 1891 come close "
       "to it; a few points lie near 0.1 to 0.2 for small n, and most points lie on the floor near 0. The Carmichael "
       "numbers 561, 1105 and 1729 are marked and lie low.")


@figure("t1-prt-liars", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 2, 0, 0.27, xlabel="n", ylabel="", xticks=[0.5, 1, 1.5, 2], xticklabels=["500", "1000", "1500", "2000"],
           yticks=[0.05, 0.1, 0.15, 0.2, 0.25], yticklabels=["0.05", "0.10", "0.15", "0.20", "1/4"], origin=(0, 0),
           over=0.02)
    c.segment((0, 0.25), (2, 0.25), color="series2", width=0.6, dash="dashed")
    for n, f in DATA:
        if n not in CARM:
            c.point((n / 1000, f), color="series1", r=0.7)
    for n in CARM:
        f = dict(DATA)[n]
        c.point((n / 1000, f), color="series2", r=1.3)
        c.label((n / 1000, f), str(n), pos="above left", size="tiny", math=False, color="series2", gap=4)
    for n in (9, 703, 1891):
        c.label((n / 1000, dict(DATA)[n]), str(n), pos="below right" if n == 9 else "right", size="tiny", math=False,
                color="series1")
