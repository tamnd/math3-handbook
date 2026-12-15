"""T1, Chapter 3, fig:qres-runs. The residues and nonresidues modulo 101 as a bar code.

For a = 1, ..., 100 a bar is dark when a is a quadratic residue modulo 101 and absent when it is a nonresidue. Half of
the bars are present, and the pattern reads the same from both ends, since -1 is a residue modulo 101. The longest run
is the seven residues 19, ..., 25, and 24 pairs a, a + 1 are both residues. The program checks these counts.
"""

from mhb.figlib import FULL, figure

P = 101
RES = [pow(a, (P - 1) // 2, P) == 1 for a in range(1, P)]
assert sum(RES) == 50 and RES == RES[::-1]
PAIRS = sum(1 for a in range(1, P - 1) if RES[a - 1] and RES[a])
assert PAIRS == (P - 4 - 1) // 4 == 24
assert all(RES[a - 1] for a in range(19, 26)) and not RES[17] and not RES[25]

ALT = ("A bar code of 100 positions for a from 1 to 100. A dark bar marks each quadratic residue modulo 101. Fifty bars "
       "are dark, the pattern is symmetric about its middle, and runs of residues and of nonresidues of lengths 1 to 7 "
       "alternate with no visible rule.")


@figure("t1-qres-runs", size=(FULL, 0.9), alt=ALT)
def code(c):
    s = 0.058
    for a in range(1, P):
        if RES[a - 1]:
            c.polygon([((a - 1) * s, 0), (a * s, 0), (a * s, 0.45), ((a - 1) * s, 0.45)], fill="series1",
                      color="series1", width=0.1)
    c.segment((0, 0), (100 * s, 0), color="muted", width=0.3)
    for a in (1, 25, 50, 75, 100):
        c.label(((a - 0.5) * s, 0), str(a), pos="below", size="scriptsize", color="muted")
