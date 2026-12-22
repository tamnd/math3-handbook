"""C9, Chapter 2, fig:owfn-goldreich-levin. The 63 votes of the decoder for one bit of a hidden word.

The hidden word is x = 10110010, written from bit 7 to bit 0. The oracle is wrong on the 51 words r whose SHA-256
values come first. The six samples are the first bytes of SHA-256 of ("r", j). These are the data of the Go test
TestDecodeExample. The program asserts the numbers of right votes for all eight bits and draws the votes for bit 4.
"""

from hashlib import sha256

from mhb.figlib import figure, style, tint

X = 0b10110010
LIES = set(sorted(range(256), key=lambda r: sha256(bytes([r])).digest())[:51])


def dot(a, b):
    return bin(a & b).count("1") & 1


def oracle(r):
    return dot(X, r) ^ (r in LIES)


SAMPLE = [sha256(b"r" + bytes([j])).digest()[0] for j in range(1, 7)]
assert SAMPLE == [65, 107, 119, 116, 197, 209]
POINT = [0] * 64
for J in range(1, 64):
    POINT[J] = POINT[J & (J - 1)] ^ SAMPLE[(J & -J).bit_length() - 1]


def votes(i):
    return [dot(X, POINT[J]) ^ oracle(POINT[J] ^ (1 << i)) for J in range(1, 64)]


RIGHT = [sum(v == X >> i & 1 for v in votes(i)) for i in range(8)]
assert RIGHT == [50, 50, 48, 54, 48, 50, 50, 48]
BIT = 4
V = votes(BIT)
assert X >> BIT & 1 == 1 and sum(V) == 48

ALT = ("A grid of 63 squares in three rows of 21, one square for each nonempty set J of the six samples. 48 squares are "
       "shaded and hold the vote 1, the right value of the bit. 15 squares are white and hold the vote 0. The majority "
       "is 1.")


@figure("c9-owfn-goldreich-levin", size=(4.8, 1.2), aspect="auto", alt=ALT)
def grid(c):
    c.view(-0.1, 21.1, -1.1, 3.1)
    for k, v in enumerate(V):
        x, y = k % 21, 2 - k // 21
        c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=tint("accent", 0.6) if v else "white",
                  color="ink", width=style.AXIS)
        c.label((x + 0.5, y + 0.5), str(v), pos="center", size="footnotesize")
    c.text((10.5, -0.3), "48 votes for 1 and 15 votes for 0", pos="below", size="footnotesize")
