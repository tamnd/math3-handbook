"""C9, Chapter 3, fig:symc-padding. The queries of a padding oracle for one byte.

The block is that of the example in the text: message MEET AT PIER 9 with the padding 02 02, and the initial value
3243f6a8885a308d313198a2e0370734. The program computes x = m + c_0, asks the 256 queries for the last byte with all other
bytes of r zero, and asserts that exactly one answer is yes, for r = 37.
"""

from mhb.figlib import figure, style, tint

M = b"MEET AT PIER 9\x02\x02"
C0 = bytes.fromhex("3243f6a8885a308d313198a2e0370734")
X = bytes(a ^ b for a, b in zip(M, C0))


def valid(block):
    p = block[-1]
    return 1 <= p <= 16 and all(b == p for b in block[-p:])


YES = [g for g in range(256) if valid(X[:15] + bytes([X[15] ^ g]))]
assert YES == [0x37]
assert X[12:].hex() == "c00e0536"

ALT = ("On the left three rows with the last four bytes of a block. The row r is 00, 00, 00, 37, the row x has four "
       "question marks, and their sum ends in 01. On the right a square grid of 16 by 16 cells, one for each value of "
       "the last byte of r. The cells before the value 37 are light, the cell 37 is dark, and the rest are white.")


@figure("c9-symc-padding", size=(5.2, 2.3), panels=2, aspect="auto", alt=ALT)
def padding(a, b):
    a.view(-1.6, 4.5, -0.6, 4.3)
    rows = ((3.2, "r", ["00", "00", "00", "37"]), (2.0, "x", ["?", "?", "?", "?"]),
            (0.5, r"x \oplus r", ["?", "?", "?", "01"]))
    for y, name, cells in rows:
        a.label((-0.8, y + 0.4), name, pos="center")
        for i, s in enumerate(cells):
            dark = i == 3 and name != "x"
            a.polygon([(i, y), (i + 1, y), (i + 1, y + 0.8), (i, y + 0.8)],
                      fill=tint("accent", 0.75) if dark else "white", color="muted", width=style.CONSTR)
            a.label((i + 0.5, y + 0.4), rf"\mathtt{{{s}}}", pos="center")
    a.segment((-0.1, 1.65), (4.1, 1.65), width=style.CONSTR)
    a.caption = "the query that succeeds"
    b.view(-1.6, 16.3, -0.3, 17.3)
    for g in range(256):
        i, j = g % 16, 15 - g // 16
        fill = "accent" if g in YES else tint("accent", 0.8) if g < YES[0] else "white"
        b.polygon([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], fill=fill, color="muted", width=0.3)
    for k in (0, 3, 7, 15):
        b.label((k + 0.5, 16.7), rf"\mathtt{{{k:x}}}", pos="center", size="footnotesize")
        b.label((-0.8, 15.5 - k), rf"\mathtt{{{k:x}}}", pos="center", size="footnotesize")
    b.caption = "queries for the last byte"
