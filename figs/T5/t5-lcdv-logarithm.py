"""T5, Chapter 4, fig:lcdv-logarithm. The valuations n - v_p(n) of the terms x^n/n with v(x) = 1 for p = 5 and p = 2.

The program computes them and checks where the least value occurs.
"""

from mhb.figlib import FULL, figure


def order(n, p):
    v = 0
    while n % p == 0:
        n, v = n // p, v + 1
    return v


NS = range(1, 13)
V5, V2 = [n - order(n, 5) for n in NS], [n - order(n, 2) for n in NS]
assert V5 == [1, 2, 3, 4, 4, 6, 7, 8, 9, 9, 11, 12] and V2 == [1, 1, 3, 2, 5, 5, 7, 5, 9, 9, 11, 10]
assert all(n - order(n, 5) > 1 for n in range(2, 400)) and all(n - order(n, 2) > 1 for n in range(3, 400))

ALT = ("Two plots of the valuation of the n-th term for n from 1 to 12. For p = 5 the values are "
       f"{', '.join(map(str, V5))}, and only the first is 1. For p = 2 they are {', '.join(map(str, V2))}, and the first "
       "two are 1.")


@figure("t5-lcdv-logarithm", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.6, 30.3, -2.0, 14.0)
    for x0, vs, p in ((0.0, V5, 5), (16.3, V2, 2)):
        for v in range(0, 13, 3):
            c.segment((x0, v), (x0 + 13, v), color="light", width=0.5)
            c.label((x0 - 0.15, v), str(v), pos="left", size="scriptsize", color="muted")
        c.segment((x0, 0), (x0, 12.6), color="ink", width=0.6)
        c.segment((x0, 0), (x0 + 13, 0), color="ink", width=0.6)
        c.segment((x0, 0), (x0 + 12.6, 12.6), color="muted", width=0.8)
        c.segment((x0, 1), (x0 + 13, 1), color="ink", width=0.9, dash="dashed")
        for n, v in zip(NS, vs):
            if v != n:
                c.arrow((x0 + n, n), (x0 + n, v + 0.35), color="muted", width=0.7)
            c.point((x0 + n, v), color="accent", r=2.3)
            if n % 2 == 0 or n == 1:
                c.label((x0 + n, -0.1), str(n), pos="below", size="scriptsize", color="muted")
        c.label((x0 + 6.5, 13.4), rf"p = {p}", pos="center", size="footnotesize")
        c.label((x0 + 13.1, 0), "n", pos="right", size="footnotesize")
