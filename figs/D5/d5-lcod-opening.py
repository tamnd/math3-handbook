"""D5, Chapter 2, fig:lcod-opening. A message row times a generator matrix gives a codeword.

G has the codewords of the messages 1000, 0100, 0010 and 0001 of the [7,4] Hamming code of A1 as rows (the data bits
sit at the places 3, 5, 6 and 7). The message is 1011, as in ex:hamming-run. The rows of G with message bit 1 are
tinted, and the program checks that their sum modulo 2 is the codeword 0110011 of A1, and that the 16 sums of rows
have least nonzero weight 3.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

G = ["1110000", "1001100", "0101010", "1101001"]
M = "1011"


def encode(m):
    return "".join(str(sum(int(a) * int(r[j]) for a, r in zip(m, G)) % 2) for j in range(7))


C = encode(M)
assert C == "0110011"
WORDS = {encode("".join(m)) for m in product("01", repeat=4)}
assert len(WORDS) == 16 and min(w.count("1") for w in WORDS if "1" in w) == 3

ALT = ("Three grids of square cells in a row. On the left is the message 1011 as a row of 4 cells. In the middle is "
       "the generator matrix G with 4 rows and 7 columns of bits, with rows 1, 3 and 4 tinted. After an equals sign "
       "comes the codeword 0110011 as a row of 7 cells.")


def cells(c, x, y, word, on):
    for j, b in enumerate(word):
        c.polygon([(x + j, y), (x + j + 1, y), (x + j + 1, y + 1), (x + j, y + 1)], color="muted", width=0.5,
                  fill=tint("accent", 0.75) if on else "white")
        c.label((x + j + 0.5, y + 0.5), b, pos="center", size="footnotesize", gap=0)


@figure("d5-lcod-opening", size=(FULL, 1.7), alt=ALT)
def opening(c):
    cells(c, 0, 1.5, M, True)
    c.label((4.6, 2), r"\cdot", pos="center")
    for i, r in enumerate(G):
        cells(c, 5.2, 3 - i, r, M[i] == "1")
    c.label((12.9, 2), "=", pos="center")
    cells(c, 13.6, 1.5, C, True)
    c.label((2, 1.2), "m", pos="below", size="footnotesize")
    c.label((8.7, -0.2), "G", pos="below", size="footnotesize")
    c.label((17.1, 1.2), "c = mG", pos="below", size="footnotesize")
