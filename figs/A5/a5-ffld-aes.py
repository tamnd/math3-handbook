"""A5, Chapter 5, fig:ffld-aes. The inverse table of F_256 = F_2[x]/(x^8 + x^4 + x^3 + x + 1), the field of AES.

A byte b_7 ... b_0 stands for b_7 x^7 + ... + b_1 x + b_0. The cell in row h and column l (h and l hexadecimal
digits) is the byte 16h + l, shaded by its inverse, from white for 0 to dark for 255; 0 has no inverse and is
shown as 0. For example the inverse of 0x53 = x^6 + x^4 + x + 1 is 0xCA = x^7 + x^6 + x^3 + x, the example of the
AES standard, and the inverse of 0x02 = x is 0x8D. The table has no visible pattern: inversion is the nonlinear step
of the cipher. The program multiplies bytes, checks that every nonzero byte has exactly one inverse, that the map
is an involution, and the two examples.
"""

from mhb.figlib import figure, tint

M = 0x11B  # x^8 + x^4 + x^3 + x + 1


def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= M
    return r


INV = [0] * 256
for a in range(1, 256):
    inv = [b for b in range(1, 256) if mul(a, b) == 1]
    assert len(inv) == 1
    INV[a] = inv[0]
assert INV[0x53] == 0xCA and INV[0x02] == 0x8D and INV[0x01] == 0x01
assert all(INV[INV[a]] == a for a in range(256))
assert sorted(INV[1:]) == list(range(1, 256))

ALT = ("A 16 by 16 grid of shaded squares, rows and columns labelled 0 to f. The square in row h and column l is the "
       "byte with hexadecimal digits h and l, shaded by its inverse in the AES field: light for small values, dark for "
       "large. The shades look random. The square at row 5, column 3 is outlined and marked CA, the inverse of 53.")


@figure("a5-ffld-aes", size=(3.5, 3.5), alt=ALT)
def heat(c):
    for a in range(256):
        h, l = a >> 4, a & 15
        x, y = l, -h
        v = INV[a]
        c.polygon([(x, y - 1), (x + 1, y - 1), (x + 1, y), (x, y)], fill=tint("accent", 1 - 0.92 * v / 255),
                  color=None)
    c.polygon([(0, 0), (16, 0), (16, -16), (0, -16)], color="muted", width=0.5)
    for k in range(16):
        d = "0123456789abcdef"[k]
        c.label((k + 0.5, 0), d, pos="above", size="scriptsize", math=False, gap=2)
        c.label((0, -k - 0.5), d, pos="left", size="scriptsize", math=False, gap=2)
    c.polygon([(3, -5), (4, -5), (4, -6), (3, -6)], color="ink", width=1.0)
    c.label((3.5, -5.5), "CA", pos="center", size="tiny", math=False, color="white")
