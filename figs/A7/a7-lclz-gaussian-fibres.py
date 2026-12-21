"""A7, Chapter 2, fig:lclz-gaussian-fibres. The fibres of Spec Z[i] -> Spec Z over 2, 3, 5, 7 and 13.

The fibre over p is Spec F_p[x]/(x^2 + 1). Over 2 it is one point with a nilpotent, drawn ringed; over 3 and 7 it is
one point with residue field F_{p^2}, drawn large and hollow; over 5 and 13 it is two points. The program finds the
roots of x^2 + 1 modulo p and checks each case.
"""

from mhb.figlib import WIDE, figure, tint

PRIMES = [2, 3, 5, 7, 13]


def roots(p):
    return [r for r in range(p) if (r * r + 1) % p == 0]


ROOTS = {p: roots(p) for p in PRIMES}
assert ROOTS == {2: [1], 3: [], 5: [2, 3], 7: [], 13: [5, 8]}
DOUBLE = {p for p in PRIMES if len(ROOTS[p]) == 1 and (2 * ROOTS[p][0]) % p == 0}
assert DOUBLE == {2}
INERT = {p for p in PRIMES if not ROOTS[p]}
assert INERT == {3, 7} and all(p % 4 == 3 for p in INERT)
assert all(p % 4 == 1 for p in PRIMES if len(ROOTS[p]) == 2)

ALT = ("A horizontal line, Spec Z, with dots at 2, 3, 5, 7 and 13. Above each dot, the fibre of Spec Z[i]: over 2 one "
       "dot with a ring around it, labeled (1 + i); over 3 and 7 one large hollow dot, labeled (3) and (7); over 5 two "
       "dots labeled (2 + i) and (2 - i); over 13 two dots labeled (3 + 2i) and (3 - 2i).")

COL = "accent"
NAMES = {2: ["(1 + i)"], 3: ["(3)"], 5: ["(2 + i)", "(2 - i)"], 7: ["(7)"], 13: ["(3 + 2i)", "(3 - 2i)"]}
# the names are the primes (p, i - r) of Z[i]: 2 + i and 2 - i have norm 5, 3 + 2i and 3 - 2i have norm 13
assert all(a * a + b * b == 5 for a, b in ((2, 1), (2, -1))) and all(a * a + b * b == 13 for a, b in ((3, 2), (3, -2)))


@figure("a7-lclz-gaussian-fibres", size=(WIDE, 1.9), alt=ALT)
def gaussian(c):
    c.segment((0.1, 0.0), (5.4, 0.0), color=tint(COL, 0.45), width=2.0)
    c.label((5.4, 0.0), r"\operatorname{Spec}\mathbb{Z}", pos="right", size="footnotesize")
    for i, p in enumerate(PRIMES):
        x = 0.5 + 1.1 * i
        c.point((x, 0.0), str(p), pos="below", color=COL)
        c.segment((x, 0.25), (x, 1.75), color=tint(COL, 0.7), width=0.6)
        ys = [1.0] if len(NAMES[p]) == 1 else [1.45, 0.55]
        for y, name in zip(ys, NAMES[p]):
            if p in INERT:
                c.point((x, y), color=COL, hollow=True, r=3.2)
            else:
                c.point((x, y), color=COL)
            if p in DOUBLE:
                c.circle((x, y), 0.12, color=COL, width=0.7)
            c.label((x + 0.08, y), name, pos="right", size="scriptsize", halo=True)
