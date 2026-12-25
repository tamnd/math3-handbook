"""A10, Chapter 2, fig:lexh-bockstein. The two traces modulo 2 of H^1(C) = Z/m for m = 2 and m = 4.

C is Z -m-> Z in the degrees 0 and 1. The three columns of each half are the elements of H^0(C/2C), H^1(C) and
H^1(C/2C), and the arrows are delta and the reduction. The program computes delta by dc = m = 2a.
"""

from mhb.figlib import FULL, figure


def delta(e, m):
    return (e * m // 2) % m


DATA = {m: ([delta(e, m) for e in range(2)], [n % 2 for n in range(m)]) for m in (2, 4)}
assert DATA[2] == ([0, 1], [0, 1])
assert DATA[4] == ([0, 2], [0, 1, 0, 1])
assert [DATA[m][1][DATA[m][0][1]] for m in (2, 4)] == [1, 0]          # beta of the class 1

ALT = ("Two diagrams with three columns of dots each: the elements of H^0(C/2C), of H^1(C) and of H^1(C/2C). On the "
       "left H^1(C) has the elements 0 and 1, and a colored path goes from 1 to 1 and then to 1. On the right H^1(C) "
       "has the elements 0, 1, 2 and 3, and a colored path goes from 1 to 2 and then to 0.")
DX, DY = 0.95, 0.4


@figure("a10-lexh-bockstein", size=(FULL, 2.7), alt=ALT)
def bockstein(c):
    for m, x0 in ((2, 0.0), (4, 2.95)):
        d, rho = DATA[m]
        cols = [(x0, 2), (x0 + DX, m), (x0 + 2 * DX, 2)]
        y = lambda n, size: (n - (size - 1) / 2) * DY
        for e in range(2):
            c.arrow((x0 + 0.08, y(e, 2)), (x0 + DX - 0.09, y(d[e], m)), color="accent" if e else "muted",
                    width=1.1 if e else 0.6)
        for n in range(m):
            hot = n == d[1]
            c.arrow((x0 + DX + 0.08, y(n, m)), (x0 + 2 * DX - 0.09, y(rho[n], 2)),
                    color="accent" if hot else "muted", width=1.1 if hot else 0.6)
        for k, (x, size) in enumerate(cols):
            for n in range(size):
                hot = n == (1, d[1], rho[d[1]])[k]
                c.point((x, y(n, size)), str(n), pos=("left", "above", "right")[k], r=2.4, size="scriptsize",
                        color="accent" if hot else "ink")
        for (x, _), t in zip(cols, ("H^0(C/2C)", "H^1(C)", "H^1(C/2C)")):
            c.label((x, 1.12), t, pos="center", size="footnotesize")
        c.label((x0 + DX / 2, -0.88), r"\delta", pos="center")
        c.label((x0 + 1.5 * DX, -0.88), r"\bmod 2", pos="center", size="footnotesize")
        c.label((x0 + DX, -1.18), rf"H^1(C) = \mathbb{{Z}}/{m}, \quad \beta(1) = {rho[d[1]]}", pos="center",
                size="footnotesize")
