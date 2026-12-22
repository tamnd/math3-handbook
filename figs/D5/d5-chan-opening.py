"""D5, Chapter 1, fig:chan-opening. One data word on its way through the [7,4] Hamming code of A1.

The program encodes the data 1011 as alg:hamming of A1 does: the data bits go to the places 3, 5, 6 and 7, and the
check bit at the place 2^j (j = 0, 1, 2) makes the number of 1s even among the places whose binary expansion has
bit j. It flips bit 5 of the codeword, computes the syndrome as the XOR of the places that hold a 1, flips the place
that the syndrome names, and reads the data back. The checks assert the words of the caption and of ex:hamming-run.
"""

from mhb.figlib import FULL, figure

DATA = [1, 0, 1, 1]
DATA_PLACES = [3, 5, 6, 7]


def encode(d):
    x = [0] * 8                        # x[1..7]
    for b, j in zip(d, DATA_PLACES):
        x[j] = b
    for k in (1, 2, 4):
        x[k] = sum(x[j] for j in range(1, 8) if j & k and j != k) % 2
    return x[1:]


def syndrome(y):
    s = 0
    for j, b in enumerate(y, start=1):
        if b:
            s ^= j
    return s


SENT = encode(DATA)
FLIP = 5
RECV = [b ^ (j == FLIP) for j, b in enumerate(SENT, start=1)]
SYN = syndrome(RECV)
FIXED = [b ^ (j == SYN) for j, b in enumerate(RECV, start=1)]
READ = [FIXED[j - 1] for j in DATA_PLACES]
assert "".join(map(str, SENT)) == "0110011"
assert "".join(map(str, RECV)) == "0110111"
assert SYN == 5 and syndrome(SENT) == 0
assert FIXED == SENT and READ == DATA

ALT = ("Five rows of boxes, one bit in each box, with the places 1 to 7 numbered on top. The first row holds the data "
       "1011 in the places 3, 5, 6 and 7. The second row is the codeword 0110011 that is sent. The third row is the "
       "received word 0110111, with the box of place 5 marked. The fourth row is the corrected word 0110011, and the "
       "last row reads the data 1011 back from the places 3, 5, 6 and 7. Notes at the right of the arrows say: "
       "encode, the wire flips bit 5, the syndrome is 101 = 5 so flip bit 5, and read the places 3, 5, 6, 7.")

GAP = 1.55


def row(c, y, bits, places, name, marked=()):
    c.text((-0.4, y + 0.5), name, pos="left", size="footnotesize")
    for j, b in zip(places, bits):
        x = j - 1
        pts = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
        if j in marked:
            c.region(pts, color="accent", k=0.45, edge="ink", width=0.6)
        elif j in DATA_PLACES:
            c.region(pts, color="accent", k=0.85, edge="ink", width=0.6)
        else:
            c.polygon(pts, color="ink", width=0.6)
        c.label((x + 0.5, y + 0.5), str(b), pos="center", size="footnotesize")


def step(c, y, words):
    c.arrow((3.5, y - 0.08), (3.5, y - GAP + 1.08), color="muted")
    c.text((7.4, y - GAP / 2 + 0.5), words, pos="right", size="footnotesize")


@figure("d5-chan-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    ys = [-k * GAP for k in range(5)]
    for j in range(1, 8):
        c.label((j - 0.5, 1.35), str(j), pos="center", size="scriptsize", color="muted")
    row(c, ys[0], DATA, DATA_PLACES, "data")
    row(c, ys[1], SENT, range(1, 8), "sent")
    row(c, ys[2], RECV, range(1, 8), "received", marked=(FLIP,))
    row(c, ys[3], FIXED, range(1, 8), "corrected", marked=(SYN,))
    row(c, ys[4], READ, DATA_PLACES, "data read")
    step(c, ys[0], "encode: checks at the places 1, 2, 4")
    step(c, ys[1], "the wire flips bit 5")
    step(c, ys[2], "syndrome 101 = 5: flip bit 5")
    step(c, ys[3], "read the places 3, 5, 6, 7")
