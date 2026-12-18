"""A5, Chapter 11, fig:aclo-fpbar. The algebraic closure of F_p as a union of finite fields.

Left: the chain F_{p^{n!}} for n = 1, ..., 5, each a subfield of the next since n! divides (n+1)!. Right: the
divisors of 12 ordered by divisibility, with an edge for each prime quotient; F_{p^m} lies in F_{p^k} exactly when m
divides k. The program checks the chain and that every divisor of 12 divides 4! = 24.
"""

import math

from mhb.figlib import figure

CHAIN = [math.factorial(n) for n in range(1, 6)]
assert CHAIN == [1, 2, 6, 24, 120] and all(b % a == 0 for a, b in zip(CHAIN, CHAIN[1:]))
DIV = [m for m in range(1, 13) if 12 % m == 0]
assert DIV == [1, 2, 3, 4, 6, 12] and all(24 % m == 0 for m in DIV)
EDGES = [(a, b) for a in DIV for b in DIV if b % a == 0 and b // a in (2, 3)]
assert len(EDGES) == 7


def omega(m):
    return sum(1 for p in (2, 3) for k in range(1, 4) if m % p ** k == 0)


POS = {m: ({1: 0, 2: -0.9, 3: 0.9, 4: -0.9, 6: 0.9, 12: 0}[m], 0.9 * omega(m)) for m in DIV}
assert [POS[m][1] for m in DIV] == [0, 0.9, 0.9, 1.8, 1.8, 2.7]


def field(e):
    return r"\mathbb{F}_{p}" if e == 1 else rf"\mathbb{{F}}_{{p^{{{e}}}}}"


ALT = ("Two panels. Left: a vertical chain of five boxes, F p, F p squared, F p to the 6, F p to the 24 and F p to "
       "the 120, joined by lines, with dots above and the algebraic closure of F p at the top. Right: the subfields F "
       "p to the m for m dividing 12, arranged as a diamond-shaped lattice: F p at the bottom, F p squared and F p "
       "cubed above it, then F p to the 4 and F p to the 6, and F p to the 12 at the top.")


@figure("a5-aclo-fpbar", size=(5.1, 2.6), panels=2, share=True, alt=ALT)
def fpbar(a, b):
    for i, e in enumerate(CHAIN):
        y = 0.62 * i
        if i:
            a.segment((0, y - 0.62 + 0.2), (0, y - 0.2), color="ink", width=0.6)
        a.rounded_rect(-0.6, y - 0.2, 0.6, y + 0.2, 0.08, color="ink", width=0.6, fill="white")
        a.label((0, y), field(e), pos="center", size="footnotesize")
        a.label((0.6, y), rf"n = {i + 1}", pos="right", size="scriptsize", color="muted")
    a.label((0, 3.0), r"\vdots", pos="center", size="footnotesize")
    a.label((0, 3.45), r"\overline{\mathbb{F}}_p = \bigcup_n \mathbb{F}_{p^{n!}}", pos="center", size="footnotesize", color="accent")
    a.view(-1.6, 1.6, -0.35, 3.7)

    for m, k in EDGES:
        b.segment(POS[m], POS[k], color="ink", width=0.6)
        (x0, y0), (x1, y1) = POS[m], POS[k]
        b.label(((x0 + x1) / 2, (y0 + y1) / 2), str(k // m), pos="left" if x0 + x1 < 0 else ("above" if x0 + x1 == 0 else "right"),
                size="scriptsize", color="accent")
    for m in DIV:
        x, y = POS[m]
        b.rounded_rect(x - 0.42, y - 0.2, x + 0.42, y + 0.2, 0.08, color="ink", width=0.6, fill="white")
        b.label((x, y), field(m), pos="center", size="footnotesize")
    b.view(-1.6, 1.6, -0.35, 3.7)
