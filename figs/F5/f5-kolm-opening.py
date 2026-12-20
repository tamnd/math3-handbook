"""F5, Chapter 12, fig:kolm-opening. Three strings of length 64 and their shortest programs in the language D.

Each string is a row of 64 cells, a filled cell for a 1: the pattern (01)^32, the first 64 binary digits of pi, and
64 bits of SHA-256 in place of coin flips. On the right a bar of the length C_D of the shortest D-program, from
describe_d, the mirror of DescribeD. The program checks the lengths of the text: 14 for the pattern and 65 for the
other two, the literal.
"""

from f5kit import tape_row
from f5kolm import c_d, describe_d, flips, pattern, pi_bits, run_d

from mhb.figlib import FULL, figure

N = 64
ROWS = [(r"\text{pattern}", pattern(N)), (r"\pi", pi_bits(N)), (r"\text{flips}", flips(N))]
CD = [c_d(x) for _, x in ROWS]
assert CD == [14, 65, 65]
assert all(run_d(describe_d(x)) == x for _, x in ROWS)
assert describe_d(pattern(N)) == "0" + "11111000001" + "01"

ALT = ("Three rows of 64 small cells, filled for a 1: the pattern 0101 and so on, the binary digits of pi, and 64 "
       "bits in place of coin flips. Right of each row a bar with the length of its shortest program in D: 14 bits "
       "for the pattern, 65 bits for pi and 65 bits for the flips.")

CW, RH = 0.105, 0.3
BAR = 0.02


@figure("f5-kolm-opening", size=(FULL, 1.5), alt=ALT)
def opening(c):
    c.view(-1.3, 9.9, -1.5, 0.45)
    for k, (name, x) in enumerate(ROWS):
        y = -0.55 * k
        c.label((-0.1, y - RH / 2), name, pos="left", size="footnotesize")
        tape_row(c, 0, y, x, CW, RH, fill_ones=True)
        x0 = N * CW + 0.3
        c.path([(x0, y - 0.05), (x0 + CD[k] * BAR, y - 0.05), (x0 + CD[k] * BAR, y - RH + 0.05),
                (x0, y - RH + 0.05)], closed=True, color=None, fill="accent")
        c.label((x0 + CD[k] * BAR + 0.08, y - RH / 2), rf"C_D = {CD[k]}", pos="right", size="footnotesize")
    c.label((N * CW / 2, 0.25), rf"\text{{{N} bits each}}", pos="center", size="scriptsize", color="muted")
