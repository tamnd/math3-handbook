"""T5, Chapter 12, fig:lhmk-reciprocity. The three symbols of a pair of odd primes for (3, 7) and (5, 7)."""

from mhb.figlib import FULL, figure


def legendre(a, p):
    return 1 if any((x * x - a) % p == 0 for x in range(1, p)) else -1


def signs(p, q):
    return [legendre(q, p), legendre(p, q), (-1) ** ((p - 1) // 2 * ((q - 1) // 2))]


PAIRS = [(3, 7), (5, 7)]
SIGNS = [signs(p, q) for p, q in PAIRS]
assert SIGNS == [[1, -1, -1], [-1, -1, 1]]

ALT = ("Two rows of three boxes. On the left the pair 3 and 7: the place 3 has 1, the place 7 has -1 and the place 2 has "
       "-1. On the right the pair 5 and 7: the place 5 has -1, the place 7 has -1 and the place 2 has 1. Boxes with -1 "
       "are filled. Under the boxes are the Legendre symbols and the sign for the residues modulo 4.")


@figure("t5-lhmk-reciprocity", size=(FULL, 1.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.2, 13.8, -1.6, 2.7)
    for (p, q), row, x0 in zip(PAIRS, SIGNS, (0.0, 7.4)):
        c.label((x0 + 3.1, 2.4), rf"p = {p}, \quad \ell = {q}", pos="center", size="footnotesize", gap=0)
        under = [rf"\left(\frac{{{q}}}{{{p}}}\right)", rf"\left(\frac{{{p}}}{{{q}}}\right)",
                 rf"(-1)^{{{(p - 1) // 2} \cdot {(q - 1) // 2}}}"]
        for k, (s, v, u) in enumerate(zip(row, (p, q, 2), under)):
            x = x0 + 2.2 * k
            box = [(x, 0), (x + 1.8, 0), (x + 1.8, 1), (x, 1)]
            if s == -1:
                c.region(box, color="accent", edge="ink", width=0.7)
            else:
                c.polygon(box, color="ink", width=0.7)
            c.label((x + 0.9, 0.5), str(s), pos="center", size="footnotesize", gap=0)
            c.label((x + 0.9, 1.5), f"v = {v}", pos="center", size="scriptsize", color="muted", gap=0)
            c.label((x + 0.9, -0.85), u, pos="center", size="footnotesize", gap=0)
            if k < 2:
                c.label((x + 2.0, 0.5), r"\cdot", pos="center", size="footnotesize", gap=0)
    c.segment((6.8, -1.4), (6.8, 2.5), color="light", width=0.6)
