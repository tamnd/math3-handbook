"""F5, Chapter 9, fig:ginc-tennenbaum. A nonstandard model of PA with the element that codes an inseparable pair.

The line is the order of the model: the standard numbers, then blocks of nonstandard numbers, each a copy of Z. N is
a nonstandard element given by overspill, and a codes A below N by the primes that divide it. On the standard part
the members of A (filled) lie in C and the members of B (hollow) do not. The program runs P_n on n for n < 8 and
draws the dots from the outputs: 0, 1, 3, 4, 6 and 7 are in A, and 2 and 5 are in B.
"""

from f5kit import program_of, run

from mhb.figlib import FULL, figure, tint

OUT = [run(program_of(n), n) for n in range(8)]
IN_A = [n for n, (h, _, r) in enumerate(OUT) if h and r == 0]
IN_B = [n for n, (h, _, r) in enumerate(OUT) if h and r == 1]
assert IN_A == [0, 1, 3, 4, 6, 7] and IN_B == [2, 5]

ALT = ("A horizontal line. On the left, the standard numbers 0, 1, 2 and so on, with the dots at 0, 1, 3, 4, 6 and 7 "
       "filled, for the members of A, and the dots at 2 and 5 hollow, for the members of B; 0 is marked in A "
       "and 2 is marked in B. A shaded band over the standard part is marked C: the n with "
       "p_n dividing a. To the right, after a gap, two blocks of dots stand for copies of Z; the element N sits in "
       "the first block and the element a in the second. A brace from 0 to N says that A and B are disjoint below "
       "N.")


@figure("f5-ginc-tennenbaum", size=(FULL, 1.45), alt=ALT)
def tennenbaum(c):
    c.view(-0.5, 11.6, -0.85, 1.5)
    c.segment((0.0, 0.0), (4.3, 0.0), color="ink", width=0.5)
    for n in range(8):
        filled, hollow = n in IN_A, n in IN_B
        c.point((0.5 * n, 0.0), r=1.9, color="accent" if filled else "ink", hollow=hollow)
    c.label((0.0, 0.0), r"0 \in A", pos="below", size="tiny", color="accent")
    c.label((1.0, 0.0), r"2 \in B", pos="below", size="tiny")
    c.label((4.25, 0.0), r"\dots", pos="right", size="scriptsize", color="muted")
    c.rounded_rect(-0.25, 0.25, 4.0, 0.6, 0.08, color=None, fill=tint("accent", 0.85))
    c.label((1.9, 0.42), r"C = \{ n : p_n \mid a \}", pos="center", size="tiny")
    for x0, mark, name in ((5.6, 7.1, "N"), (8.6, 10.1, "a")):
        c.segment((x0, 0.0), (x0 + 2.6, 0.0), color="ink", width=0.5)
        c.label((x0, 0.0), r"\dots", pos="left", size="scriptsize", color="muted")
        c.label((x0 + 2.6, 0.0), r"\dots", pos="right", size="scriptsize", color="muted")
        for k in range(5):
            c.point((x0 + 0.5 + 0.4 * k, 0.0), r=1.1)
        c.point((mark, 0.0), r=2.2, color="accent")
        c.label((mark, 0.0), name, pos="below", size="scriptsize", color="accent")
    c.label((8.4, -0.6), r"\text{copies of } \mathbb{Z}", pos="center", size="tiny", color="muted")
    c.brace((0.0, 0.75), (7.1, 0.75), r"A \cap B = \emptyset \text{ below } N", size="tiny")
