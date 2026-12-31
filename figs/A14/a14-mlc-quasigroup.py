"""A14, Chapter 8, fig:mlc-quasigroup. Left: the Latin square of x . y = 2x + 2y on Z/3. Right: the values of
p(x, y, z) = (x / (y \\ y)) . (y \\ z) for x = 0, as a table in y and z. Checked: the table is a Latin square, the
divisions computed by search satisfy the four quasigroup laws, and p(x, y, z) = x - y + z mod 3 for all x, y, z."""

from mhb.figlib import figure

Q = range(3)


def mul(x, y):
    return (2 * x + 2 * y) % 3


def ldiv(x, y):
    return next(w for w in Q if mul(x, w) == y)


def rdiv(x, y):
    return next(w for w in Q if mul(w, y) == x)


def p(x, y, z):
    return mul(rdiv(x, ldiv(y, y)), ldiv(y, z))


assert all(sorted(mul(x, y) for y in Q) == [0, 1, 2] and sorted(mul(y, x) for y in Q) == [0, 1, 2] for x in Q)
assert all(ldiv(x, mul(x, y)) == y and mul(x, ldiv(x, y)) == y and rdiv(mul(x, y), y) == x
           and mul(rdiv(x, y), y) == x for x in Q for y in Q)
assert all(p(x, y, z) == (x - y + z) % 3 for x in Q for y in Q for z in Q)

ALT = ("Two 3 by 3 tables. Left: the table of x times y equals 2x plus 2y modulo 3, with rows x and columns y; its "
       "rows are 0 2 1, 2 1 0 and 1 0 2. Right: the table of p of 0, y, z, with rows y and columns z; its rows are "
       "0 1 2, 2 0 1 and 1 2 0.")


def table(c, f, corner, rname, cname):
    for k in Q:
        c.label((k + 1, 0), str(k), pos="center", color="muted")
        c.label((0, -k - 1), str(k), pos="center", color="muted")
        for j in Q:
            c.label((j + 1, -k - 1), str(f(k, j)), pos="center")
    c.segment((0.5, 0.4), (0.5, -3.4), color="muted")
    c.segment((-0.4, -0.5), (3.4, -0.5), color="muted")
    c.label((0, 0), corner, pos="center", size="scriptsize")
    c.text((2, 0.75), f"columns {cname}, rows {rname}", size="scriptsize", color="muted")


@figure("a14-mlc-quasigroup", size=(4.4, 1.7), panels=2, cols=2, alt=ALT)
def quasigroup(c1, c2):
    table(c1, mul, r"\cdot", "x", "y")
    table(c2, lambda y, z: p(0, y, z), r"p(0, y, z)", "y", "z")
