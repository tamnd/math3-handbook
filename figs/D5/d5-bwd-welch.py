"""D5, Chapter 8, fig:bwd-welch. The word of fig:bwd-opening with the polynomials E and N = fE.

The program computes E = (x - 1)(x - 4)(x - 6) and N = fE over F_13 and checks N(x) = y E(x) at the nine points.
"""

from mhb.figlib import FULL, figure

P, XS = 13, range(9)


def value(f, x):
    return sum(a * x**i for i, a in enumerate(f)) % P


def mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            r[i + j] = (r[i + j] + u * v) % P
    return r


F, Y, WRONG = [3, 5, 1], [3, 2, 4, 1, 7, 1, 11, 9, 3], [1, 4, 6]
E = [1]
for a in WRONG:
    E = mul(E, [-a % P, 1])
N = mul(F, E)
assert E == [2, 8, 2, 1] and N == [6, 8, 9, 8, 7, 1]
f, e, n = ([value(g, x) for x in XS] for g in (F, E, N))
ye = [y * v % P for y, v in zip(Y, e)]
assert ye == n and [x for x in XS if f[x] != Y[x]] == [x for x in XS if e[x] == 0] == WRONG
ROWS = [("x", list(XS)), ("f(x)", f), ("y", Y), ("E(x)", e), (r"y\,E(x)", ye), ("f(x)\\,E(x)", n)]


def words(v):
    return ", ".join(map(str, v))


ALT = (f"A table with nine columns for x = 0 to 8. Row f: {words(f)}. Row y: {words(Y)}. Row E: {words(e)}. The rows y "
       f"times E and f times E are equal: {words(n)}. The columns 1, 4 and 6 are shaded.")


@figure("d5-bwd-welch", size=(FULL, 2.2), aspect="auto", alt=ALT)
def draw(c):
    for x in WRONG:
        c.region([(x, 0), (x + 1, 0), (x + 1, -6), (x, -6)], color="accent")
    for r, (name, v) in enumerate(ROWS):
        c.label((-0.15, -r - 0.5), name, pos="left", size="footnotesize")
        for x, a in enumerate(v):
            c.label((x + 0.5, -r - 0.5), str(a), pos="center", size="footnotesize", gap=0,
                    color="muted" if r == 0 else "ink")
    for r in (0, 1, 3, 4, 6):
        c.segment((-1.3, -r), (9, -r), color="muted", width=0.5)
