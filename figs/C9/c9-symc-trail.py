"""C9, Chapter 3, fig:symc-trail. The best trail through three rounds of the small cipher.

The Go package symmetric searches all trails over three rounds and finds the trail b0b0, 00a0, 2000, 0808. This program
draws it and checks that its probability is 9/256. The wires of its active bits are drawn in the accent colour.
"""

from mhb.figlib import figure, style, tint

S = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8, 0x3, 0xA, 0x6, 0xC, 0x5, 0x9, 0x0, 0x7]
TABLE = [[sum(S[x] ^ S[x ^ a] == b for x in range(16)) for b in range(16)] for a in range(16)]
IN = [0xB0B0, 0x00A0, 0x2000, 0x0808]


def nib(x, j):
    return x >> 4 * j & 15


def move(x):
    return sum((x >> (4 * j + i) & 1) << (4 * i + j) for i in range(4) for j in range(4))


OUT, COUNTS, P = [], [], 1.0
for r in range(3):
    OUT.append(move(IN[r + 1]))
    row = [TABLE[nib(IN[r], j)][nib(OUT[r], j)] for j in range(4)]
    COUNTS.append(row)
    for n in row:
        P *= n / 16
assert P == 9 / 256
assert OUT == [0x2020, 0x0080, 0x5000]

ALT = ("Four rows of four boxes, with sixteen wires that cross between the rows. In the first row the first and third "
       "box are shaded, with probability 1/2 each. Their marked wires lead to the third box of the second row, with "
       "probability 3/8, then to the first box of the third row, with 3/8, and from there to the second and the fourth "
       "box of the last row.")
X = 1.3  # distance of two boxes


def wire(part, bit):
    return (3 - part) * X + 0.13 + (3 - bit) * 0.247


@figure("c9-symc-trail", size=(5.2, 3.5), aspect="auto", alt=ALT)
def trail(c):
    c.view(-1.35, 6.5, -0.45, 6.75)
    tops = [6.0, 4.15, 2.3, 0.45]
    h = 0.55
    for shade in (0, 1):
        for r, y in enumerate(tops):
            for j in range(4):
                for i in range(4):
                    up = IN[r] >> (4 * j + i) & 1
                    if up == shade:
                        c.segment((wire(j, i), y + 0.28), (wire(j, i), y), color="accent" if up else "muted",
                                  width=1.4 if up else 0.35)
                    if r < 3:
                        on = OUT[r] >> (4 * j + i) & 1
                        if on == shade:
                            c.segment((wire(j, i), y - h), (wire(i, j), tops[r + 1] + 0.28),
                                      color="accent" if on else "muted", width=1.4 if on else 0.35)
    for r, y in enumerate(tops):
        for j in range(4):
            x, act = (3 - j) * X, nib(IN[r], j)
            c.polygon([(x, y - h), (x + 1, y - h), (x + 1, y), (x, y)], width=style.CONSTR,
                      fill=tint("accent", 0.75) if act else "white", color="accent" if act else "muted")
            if act:
                name = "?" if r == 3 else {8: r"\tfrac12", 6: r"\tfrac38"}[COUNTS[r][j]]
                c.label((x + 0.5, y - h / 2), name, pos="center")
        c.text((-0.75, y - h / 2), f"round {r + 1}", size="footnotesize")
        c.label((5.8, y + 0.28), rf"\mathtt{{{IN[r]:04x}}}", pos="center")
