"""C1, Chapter 5, fig:tgi-bit-reversal. The bit reversal permutation of 0, ..., 15.

Each index j on the left, written with four bits, is joined to the index on the right whose bits are those of j in
reverse order. The program checks that the permutation is its own inverse, that it has the 4 fixed points 0, 6, 9,
15, and that it agrees with the Go test (0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15).
"""

from _tgi import bit_reverse
from mhb.figlib import FULL, figure, style

N = 16
REV = [int(r) for r in bit_reverse(N)]
assert REV == [0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15]
assert all(REV[REV[j]] == j for j in range(N))
assert [j for j in range(N) if REV[j] == j] == [0, 6, 9, 15]

ALT = ("Two rows of sixteen labels, each an index from 0 to 15 with its four bits, as 3 = 0011. Lines join each "
       "index in the top row to its bit reversal in the bottom row: 1 = 0001 goes to 8 = 1000, 3 = 0011 to "
       "12 = 1100, and so on. The four indices 0, 6, 9 and 15 are joined to themselves by straight vertical lines in "
       "the accent colour.")


@figure("c1-tgi-bit-reversal", size=(FULL, 2.1), aspect="auto", alt=ALT)
def bitrev(c):
    for j in range(N):
        fixed = REV[j] == j
        c.segment((j, 1), (REV[j], 0), color="accent" if fixed else "muted",
                  width=style.VECTOR if fixed else style.CONSTR)
        c.point((j, 1), r=1.3)
        c.point((j, 0), r=1.3)
        bits = format(j, "04b")
        c.label((j, 1), f"{j}", pos="above", size="footnotesize", gap=3)
        c.text((j, 1.38), bits, pos="above", size="scriptsize")
        c.label((j, 0), f"{j}", pos="below", size="footnotesize", gap=3)
        c.text((j, -0.38), bits, pos="below", size="scriptsize")
