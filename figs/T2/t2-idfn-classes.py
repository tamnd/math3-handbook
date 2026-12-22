"""T2, Chapter 3, fig:idfn-classes. The ideals of Z[sqrt(-5)] with norm at most 50, sorted by their class.

An ideal is c(Z a + Z (b + s)) with a | b^2 + 5 and 0 <= b < a, and its norm is a c^2. The program lists them, looks for a
generator among the elements of that norm, and checks the counts 73 = 36 + 37. It checks that each ideal without a
generator gets one after multiplication by p2 = (2, 1 + s), and that no norm occurs in both classes.
"""

from mhb.figlib import FULL, figure

LIMIT = 50


def member(t, x):
    c, a, b = t
    return x[1] % c == 0 and (x[0] - x[1] * b) % (c * a) == 0


def generator(t, n):
    return any(x * x + 5 * y * y == n and member(t, (x, y)) for y in range(-5, 6) for x in range(-11, 12))


def with_p2(t):
    """Is t p2 principal? It has the norm 2n; look for g of norm 2n in t with g in p2 and t p2 = (g)."""
    c, a, b = t
    n = a * c * c
    prods = [(u[0] * v[0] - 5 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])
             for u in ((c * a, 0), (c * b, c)) for v in ((2, 0), (1, 1))]
    for y in range(-5, 6):
        for x in range(-11, 12):
            if x * x + 5 * y * y == 2 * n:               # all products are multiples of g = x + y s
                if all((p[0] * x + 5 * p[1] * y) % (2 * n) == 0 and (p[1] * x - p[0] * y) % (2 * n) == 0
                       for p in prods):
                    return True
    return False


ROWS = {}
for c in range(1, 8):
    for a in range(1, LIMIT // (c * c) + 1):
        for b in range(a):
            if (b * b + 5) % a == 0:
                t, n = (c, a, b), a * c * c
                g = generator(t, n)
                assert g != with_p2(t)
                ROWS.setdefault(n, [0, 0])[0 if g else 1] += 1
assert sum(r[0] for r in ROWS.values()) == 36 and sum(r[1] for r in ROWS.values()) == 37
assert all(0 in r for r in ROWS.values())

ALT = ("Dots over a horizontal line from norm 1 to norm 50. Above the line stand 36 dots, for example one at 1, two "
       "at 6, three at 9 and four at 21. Below it hang 37 dots, for example one at 2, two at 3 and four at 27. No "
       "norm has dots on both sides.")


@figure("t2-idfn-classes", size=(FULL, 2.2), alt=ALT, aspect="auto")
def plot(c):
    c.segment((0, 0), (51, 0), color="ink", width=0.8)
    for n, (up, down) in ROWS.items():
        for k in range(up):
            c.point((n, k + 1), color="accent", r=2.0)
        for k in range(down):
            c.point((n, -k - 1), color="ink", hollow=True, r=2.0)
    c.segment((0, -5.2), (51, -5.2), color="muted", width=0.5)
    for n in (1, 10, 20, 30, 40, 50):
        c.tick((n, -5.2), (0, 1))
        c.label((n, -5.2), str(n), pos="below", size="footnotesize")
    c.text((1, 4.4), "principal", pos="right", color="accent", size="footnotesize")
    c.text((6, -3.9), "class of $\\mathfrak{p}_2$", pos="right", size="footnotesize")
    c.text((51, -5.2), "norm", pos="right", size="footnotesize")
