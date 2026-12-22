"""D5, Chapter 2, fig:lcod-columns. The columns of the check matrix of the Hamming code, with three that add to zero.

The matrix is eq:hamming-matrix of A1: column j is the number j in base two, with the lowest digit on top. The
program checks that no column is zero, that no two columns are equal, that columns 1, 2 and 3 add to zero modulo 2,
that exactly 7 sets of three columns add to zero, and that 1110000 is a codeword. So the least number of dependent
columns is 3.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

COLS = [tuple(j >> i & 1 for i in range(3)) for j in range(1, 8)]
H = ["".join(str(col[i]) for col in COLS) for i in range(3)]
assert H == ["1010101", "0110011", "0001111"]
assert all(any(col) for col in COLS) and len(set(COLS)) == 7


def zero(js):
    return all(sum(COLS[j][i] for j in js) % 2 == 0 for i in range(3))


TRIPLES = [js for js in combinations(range(7), 3) if zero(js)]
assert (0, 1, 2) in TRIPLES and len(TRIPLES) == 7
WORD = "1110000"

ALT = ("Seven columns of three bits, numbered 1 to 7, side by side with gaps, after the sign H =. Column j is the number "
       "j in base two. Columns 1, 2 and 3 are tinted and have a thick frame. Beside the columns stand the words: columns "
       "1, 2 and 3 add to zero. Below the columns is the word c = 1110000, one bit under each column.")


@figure("d5-lcod-columns", size=(4.6, 2.0), alt=ALT)
def columns(c):
    for j, col in enumerate(COLS):
        x, on = 1.35 * j, j < 3
        for i, b in enumerate(col):
            c.polygon([(x, -i), (x + 1, -i), (x + 1, 1 - i), (x, 1 - i)], color="light", width=0.4,
                      fill=tint("accent", 0.75) if on else "white")
            c.label((x + 0.5, 0.5 - i), str(b), pos="center", size="footnotesize", gap=0)
        c.polygon([(x, -2), (x + 1, -2), (x + 1, 1), (x, 1)], color="ink" if on else "muted", width=1.2 if on else 0.5)
        c.label((x + 0.5, 1.1), str(j + 1), pos="above", size="scriptsize", color="muted")
        c.label((x + 0.5, -2.95), WORD[j], pos="center", size="footnotesize", color="accent" if on else "muted", gap=0)
    c.label((-0.3, -0.5), "H =", pos="left", size="footnotesize")
    c.label((-0.3, -2.95), "c =", pos="left", size="footnotesize")
    c.text((9.7, -0.5), "columns 1, 2 and 3", pos="right", size="scriptsize")
    c.text((9.7, -1.1), "add to zero", pos="right", size="scriptsize")
