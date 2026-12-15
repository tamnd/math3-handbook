"""S20, Chapter 6, fig:sig-count (02-sig-counting.md).

A number line from 3 to 11 with dots at k = 4, ..., 10, the values of the index of sum_{k=4}^{10} a_k. The dots are
numbered 1 to 7 above, and a brace below spans the 10 - 4 = 6 gaps of length 1.
"""
from mhb.figlib import FULL, figure

ks = list(range(4, 11))
assert len(ks) == 10 - 4 + 1 == 7 and len(ks) - 1 == 10 - 4 == 6


@figure("s20-sig-count", size=(FULL * 0.85, 1.7), alt="A number line from 3 to 11. Dots sit at 4, 5, 6, 7, 8, 9 and 10, numbered 1 to 7 above. A brace below spans from 4 to 10 and says 10 minus 4 is 6 gaps. The text says there are 7 dots, one more than the gaps.")
def count(c):
    c.number_line(3, 11, 1, arrows="->")
    for i, k in enumerate(ks):
        c.point((k, 0), color="accent", r=2.6)
        c.label((k, 0.3), str(i + 1), pos="above", size="footnotesize", color="accent")
    c.brace((10, -0.6), (4, -0.6), r"10 - 4 = 6 \text{ gaps}", size="small")
    c.text((7, 1.25), "$7$ dots: one more than the gaps", pos="center", size="small")
