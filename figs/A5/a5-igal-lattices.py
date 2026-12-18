"""A5, Chapter 12, fig:igal-lattices. Open subgroups of the profinite integers beside the subfields of the closure.

For n | 12 the open subgroup n Zhat of Zhat = Gal(closure of F_p / F_p) fixes F_(p^n), and its index n is the degree
[F_(p^n) : F_p]. Both panels put n at height log2 n, so Zhat sits at the bottom with F_p, and the edges carry the
indices (left) and degrees (right), 2 or 3. The closed subgroup {0} sits at the top with the whole closure, above a
dotted gap. Beside Zhat is the subgroup Z of the powers of the Frobenius: it is dense, its closure is Zhat, and it
fixes F_p too. The program checks the divisibility and that index equals degree on each edge.
"""

import math

from mhb.figlib import figure

DIVS = [n for n in range(1, 13) if 12 % n == 0]
assert DIVS == [1, 2, 3, 4, 6, 12]
EDGES = [(m, n) for m in DIVS for n in DIVS if n % m == 0 and n // m in (2, 3)]
assert len(EDGES) == 7
TOP = 0.62 * math.log2(12) + 0.95


def pos(n):
    a = (n & -n).bit_length() - 1
    b = 1 if n % 3 == 0 else 0
    return (1.1 * b - 0.7 * a, 0.62 * math.log2(n))


GROUP = {n: (r"\widehat{\mathbb{Z}}" if n == 1 else r"%d\widehat{\mathbb{Z}}" % n) for n in DIVS}
FIELD = {n: (r"\mathbb{F}_{p}" if n == 1 else r"\mathbb{F}_{p^{%d}}" % n) for n in DIVS}

ALT = ("Two lattices side by side. Left: the subgroups n times Zhat for n dividing 12, with Zhat at the bottom and "
       "12 Zhat highest, the edges labelled 2 and 3; above it, after a dotted line, the subgroup 0. Beside Zhat at "
       "the bottom, joined by a dashed line, is the subgroup Z of the powers of the Frobenius, marked dense. Right: "
       "the fields F p to the n in the same places, with F p at the bottom and the algebraic closure at the top.")


def draw(c, name, top, side):
    for m, n in EDGES:
        (x0, y0), (x1, y1) = pos(m), pos(n)
        c.segment((x0, y0), (x1, y1), color="ink", width=0.6)
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), str(n // m), pos="left" if n // m == 2 else "right",
                size="footnotesize", color="accent")
    x12, y12 = pos(12)
    c.segment((x12, y12 + 0.2), (x12, TOP - 0.2), color="muted", width=0.6, dash="dotted")
    c.label((x12, TOP), top, pos="center", size="footnotesize")
    for n in DIVS:
        x, y = pos(n)
        c.rounded_rect(x - 0.4, y - 0.19, x + 0.4, y + 0.19, 0.07, color="ink", width=0.6, fill="white")
        c.label((x, y), name[n], pos="center", size="footnotesize")
    if side:
        c.segment((0.4, 0.0), (1.05, 0.0), color="accent", width=0.6, dash="dashed")
        c.rounded_rect(1.05, -0.19, 1.95, 0.19, 0.07, color="accent", width=0.6, fill="white")
        c.label((1.5, 0.0), r"\mathbb{Z} = \langle\operatorname{Fr}\rangle", pos="center", size="footnotesize")
        c.text((1.5, -0.19), "dense", pos="below", size="scriptsize", color="accent")
    c.view(-1.95, 2.0, -0.5, TOP + 0.2)


@figure("a5-igal-lattices", size=(5.3, 2.6), panels=2, share=True, alt=ALT)
def lattices(a, b):
    draw(a, GROUP, r"\{0\}", True)
    draw(b, FIELD, r"\overline{\mathbb{F}}_{p}", False)
