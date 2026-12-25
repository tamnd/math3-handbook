"""C9, Chapter 3, fig:symc-aes-round. The four steps of a round of AES on the state of 4 by 4 bytes.

The data are round 1 of the example in FIPS 197, Appendix B. The program computes the S-box from inverses in the field
with 256 elements and carries out the round. It asserts the states after each step as the standard prints them.
"""

from mhb.figlib import figure, style, tint


def mul(a, b):
    p = 0
    while b:
        if b & 1:
            p ^= a
        a = a << 1 ^ (0x11B if a & 0x80 else 0)
        b >>= 1
    return p


def sbox(x):
    inv = next((y for y in range(256) if mul(x, y) == 1), 0)
    r = inv
    for j in range(1, 5):
        r ^= (inv << j | inv >> 8 - j) & 0xFF
    return r ^ 0x63


def state(s):
    b = bytes.fromhex(s)
    return [[b[4 * c + r] for c in range(4)] for r in range(4)]


M = (2, 3, 1, 1)
START = state("193de3bea0f4e22b9ac68d2ae9f84808")
SUB = [[sbox(v) for v in row] for row in START]
SHIFT = [[SUB[r][(c + r) % 4] for c in range(4)] for r in range(4)]
MIX = [[mul(M[0], SHIFT[r][c]) ^ mul(M[1], SHIFT[(r + 1) % 4][c]) ^ SHIFT[(r + 2) % 4][c] ^ SHIFT[(r + 3) % 4][c]
        for c in range(4)] for r in range(4)]
KEY = state("a0fafe1788542cb123a339392a6c7605")
END = [[a ^ b for a, b in zip(p, q)] for p, q in zip(MIX, KEY)]
assert SUB == state("d42711aee0bf98f1b8b45de51e415230")
assert SHIFT == state("d4bf5d30e0b452aeb84111f11e2798e5")
assert MIX == state("046681e5e0cb199a48f8d37a2806264c")
assert END == state("a49c7ff2689f352b6b5bea43026a5049")

ALT = ("Five squares of four by four bytes in a row, joined by arrows with the words SubBytes, ShiftRows, MixColumns and "
       "AddRoundKey. Four bytes are shaded. In the first two squares they lie on the broken diagonal 19, f4, 8d, 08 "
       "and d4, bf, 5d, 30. In the third they fill the first column, and they stay there in the last two.")


@figure("c9-symc-aes-round", size=(5.3, 1.5), aspect="auto", alt=ALT)
def aes_round(c):
    c.view(-0.2, 28.2, -0.6, 5.0)
    steps = ("SubBytes", "ShiftRows", "MixColumns", "AddRoundKey")
    for i, s in enumerate((START, SUB, SHIFT, MIX, END)):
        x0 = 6 * i
        for r in range(4):
            for k in range(4):
                on = k == r if i < 2 else k == 0
                x, y = x0 + k, 3 - r
                c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="muted", width=style.CONSTR,
                          fill=tint("accent", 0.65) if on else "white")
                c.label((x + 0.5, y + 0.5), rf"\mathtt{{{s[r][k]:02x}}}", pos="center", size="scriptsize")
        if i < 4:
            c.arrow((x0 + 4.25, 2), (x0 + 5.75, 2))
            c.text((x0 + 5, 4.55), steps[i], size="scriptsize")
