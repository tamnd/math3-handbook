"""A2, Chapter 5, fig:minp-divisor-lattice. The monic divisors of (x - 2)^2 (x - 3) and the ones that kill D.

The divisors are (x - 2)^a (x - 3)^b with 0 <= a <= 2 and 0 <= b <= 1, six of them. A line joins two divisors when
one is the other times x - 2 or x - 3. For D = diag(2, 2, 3) the divisors with p(D) = 0 are the multiples of
m_D = (x - 2)(x - 3): the two with a >= 1 and b = 1. The method: the program evaluates each divisor at the diagonal
entries of D, since p(D) = diag(p(2), p(2), p(3)).
"""

from mhb.figlib import WIDE, figure, style

DIAG = (2, 2, 3)


def kills(a, b):
    return all((t - 2) ** a * (t - 3) ** b == 0 for t in DIAG)


NODES = [(a, b) for a in range(3) for b in range(2)]
KILL = [n for n in NODES if kills(*n)]
assert len(NODES) == 6
assert KILL == [(1, 1), (2, 1)]                             # the multiples of (x - 2)(x - 3)


def pos(a, b):
    return (1.6 * a - 1.9 * b, 0.9 * a + 0.9 * b)


def name(a, b):
    if a + b == 1:
        return "x - 2" if a else "x - 3"
    f = {0: "", 1: "(x - 2)", 2: "(x - 2)^2"}[a] + ("(x - 3)" if b else "")
    return f or "1"


ALT = ("A diagram of six labelled points joined by lines: 1 at the bottom, x - 2 and x - 3 above it, then "
       "(x - 2) squared and (x - 2)(x - 3), and (x - 2) squared times (x - 3) at the top. The two points "
       "(x - 2)(x - 3) and (x - 2) squared times (x - 3) carry rings: they kill D.")


@figure("a2-minp-divisor-lattice", size=(WIDE, 2.5), alt=ALT)
def divisor_lattice(c):
    for a, b in NODES:
        if a < 2:
            c.segment(pos(a, b), pos(a + 1, b), color="muted", width=style.CTRL)
        if b < 1:
            c.segment(pos(a, b), pos(a, b + 1), color="muted", width=style.CTRL)
    for a, b in NODES:
        k = (a, b) in KILL
        c.point(pos(a, b), color="accent" if k else "ink")
        if k:
            c.circle(pos(a, b), 0.16, color="accent", width=style.VECTOR)
        c.label(pos(a, b), name(a, b), pos="right" if b == 0 else "left", color="accent" if k else "ink", gap=12 if k else 5)
    c.text(pos(1, 1), "m_D", pos="above", color="accent", math=True, gap=12)
