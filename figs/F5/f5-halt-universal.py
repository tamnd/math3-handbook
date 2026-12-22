"""F5, Chapter 6, fig:halt-universal. The universal program of alg:halt-universal as a loop.

A box for the start, the fetch, three tests and the three ways an instruction changes G and l. The output R_0 is
the exponent of 2 in G. The
program checks the loop on Add with the input 1, 1 (f5halt.universal_trace): nine rounds, the last fetches 0, and the
exponent of 2 in G is then 2.
"""

from f5kit import ADD, box
from f5halt import code, exponent, universal_trace

from mhb.figlib import FULL, figure

ROWS = universal_trace(code(ADD), 1, 1)
assert len(ROWS) == 9 and ROWS[-1][1] == 0 and exponent(ROWS[-1][2], 2) == 2

ALT = ("A flowchart. A start box sets G to 3 to the x_1 times 5 to the x_2 and so on, and l to 1. A fetch box sets c "
       "to entry(e, l). A test c = 0? leads on yes to a box return R_0, the exponent of 2 in G. On no, a test c odd? "
       "leads on yes to a box inc(r): G times p_(r+1), l plus 1, and on no to a test p_(r+1) divides G?, whose yes "
       "box divides G by p_(r+1) and adds 1 to l, and whose no box sets l to j. Arrows from the three boxes go back "
       "to the fetch.")


@figure("f5-halt-universal", size=(FULL, 2.6), alt=ALT)
def universal(c):
    c.view(-0.1, 6.3, -0.15, 3.05)
    box(c, 0.0, 2.45, 1.7, 2.95, r"G \leftarrow p_2^{x_1} \cdots p_{k+1}^{x_k},\ \ell \leftarrow 1", math=True,
        size="footnotesize")
    c.arrow((1.7, 2.7), (2.1, 2.7), width=0.6)
    box(c, 2.1, 2.45, 3.6, 2.95, r"c \leftarrow \operatorname{entry}(e, \ell)", math=True, size="footnotesize")
    c.arrow((3.6, 2.7), (4.0, 2.7), width=0.6)
    box(c, 4.0, 2.45, 4.9, 2.95, r"c = 0?", accent=True, math=True, size="footnotesize")
    c.arrow((4.9, 2.7), (5.2, 2.7), width=0.6)
    c.text((5.05, 2.72), "yes", pos="above", size="scriptsize")
    box(c, 5.2, 2.45, 6.2, 2.95, r"\text{return } R_0", math=True, size="footnotesize")
    # c is not 0: down to the second test
    c.arrow((4.45, 2.45), (4.45, 1.95), width=0.6)
    c.text((4.48, 2.2), "no", pos="right", size="scriptsize")
    box(c, 4.0, 1.45, 4.9, 1.95, r"c\ \text{odd}?", accent=True, math=True, size="footnotesize")
    c.arrow((4.0, 1.7), (3.6, 1.7), width=0.6)
    c.text((3.8, 1.72), "yes", pos="above", size="scriptsize")
    box(c, 1.6, 1.4, 3.6, 2.0, r"\mathrm{inc}(r)\colon\ G \leftarrow G \cdot p_{r+1},\ \ell \leftarrow \ell + 1",
        math=True, size="footnotesize")
    c.arrow((4.45, 1.45), (4.45, 0.95), width=0.6)
    c.text((4.48, 1.2), "no", pos="right", size="scriptsize")
    box(c, 3.95, 0.45, 5.05, 0.95, r"p_{r+1} \mid G?", accent=True, math=True, size="footnotesize")
    c.arrow((3.95, 0.7), (3.6, 0.7), width=0.6)
    c.text((3.775, 0.72), "yes", pos="above", size="scriptsize")
    box(c, 1.6, 0.4, 3.6, 1.0, r"\mathrm{dec}(r, j)\colon\ G \leftarrow G / p_{r+1},\ \ell \leftarrow \ell + 1",
        math=True, size="footnotesize")
    c.arrow((5.05, 0.7), (5.3, 0.7), width=0.6)
    c.text((5.17, 0.72), "no", pos="above", size="scriptsize")
    box(c, 5.3, 0.45, 6.2, 0.95, r"\ell \leftarrow j", math=True, size="footnotesize")
    # back to the fetch
    c.path([(1.6, 1.7), (1.3, 1.7)], width=0.6)
    c.path([(1.6, 0.7), (1.3, 0.7), (1.3, 2.2)], width=0.6)
    c.path([(5.75, 0.45), (5.75, 0.05), (1.3, 0.05), (1.3, 0.7)], width=0.6)
    c.path([(1.3, 2.2), (2.85, 2.2)], width=0.6)
    c.arrow((2.85, 2.2), (2.85, 2.43), width=0.6)
