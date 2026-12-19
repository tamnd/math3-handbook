"""A4, Chapter 9, fig:snf-lattice-quotient. The quotient Z^2 / N for N spanned by (2, 4) and (6, 2).

With P = [[1, 0], [2, -1]] the map v -> Pv sends N onto 2Z + 10Z, so (a, b) -> (a mod 2, (2a - b) mod 10) is an
isomorphism Z^2 / N -> Z/2 + Z/10 (ex:snf-lattice-quotient). The program finds the points (a, b) = s (2, 4) +
t (6, 2) with 0 <= s, t < 1, checks that there are 20 = |det| of them and that their 20 labels are distinct, and
checks the test for N against the span.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

X0, X1, Y0, Y1 = -1, 9, -1, 7
PTS = [(a, b) for a in range(X0, X1 + 1) for b in range(Y0, Y1 + 1)]


def in_n(p):
    a, b = p
    return a % 2 == 0 and (2 * a - b) % 10 == 0


SPAN = {(2 * s + 6 * t, 4 * s + 2 * t) for s in range(-10, 11) for t in range(-10, 11)}
assert all(in_n(p) == (p in SPAN) for p in PTS)


def coords(p):
    a, b = p
    return Fraction(6 * b - 2 * a, 20), Fraction(4 * a - 2 * b, 20)


INSIDE = [p for p in PTS if all(0 <= x < 1 for x in coords(p))]
LABEL = {p: (p[0] % 2, (2 * p[0] - p[1]) % 10) for p in INSIDE}
assert len(INSIDE) == 20 and len(set(LABEL.values())) == 20
assert LABEL[(1, 2)] == (1, 0) and LABEL[(0, 0)] == (0, 0)

ALT = ("The points of Z^2 for x from -1 to 9 and y from -1 to 7. The points of N, among them (0, 0), (2, 4), (6, 2) "
       "and (8, 6), are circled. The parallelogram with these four corners is shaded, and each of the twenty points "
       "in it, with two of its sides included, carries a pair such as (0, 0), (1, 0) or (1, 7).")


@figure("a4-snf-lattice-quotient", size=(FULL * 0.85, 3.3), alt=ALT)
def lattice_quotient(c):
    c.view(X0 - 0.4, X1 + 0.4, Y0 - 0.4, Y1 + 0.4)
    c.region([(0, 0), (2, 4), (8, 6), (6, 2)], color="accent", edge="accent", width=0.5)
    for p in PTS:
        if in_n(p):
            c.circle(p, 0.22, color="accent", width=0.8)
        c.point(p, color="ink" if p in LABEL else "muted", r=1.0)
    for p, (u, v) in LABEL.items():
        pos, gap = {(0, 0): ("below", 7.5), (1, 2): (153, 2.5), (3, 1): (-72, 2.5),
                    (2, 1): ("above", 1.5), (5, 2): ("above", 1.5)}.get(p, ("below", 1.5))
        c.label(p, f"{u},{v}", pos=pos, size="scriptsize", gap=gap)
