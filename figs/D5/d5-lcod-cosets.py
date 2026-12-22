"""D5, Chapter 2, fig:lcod-cosets. The standard array of a [5,2] binary code: its 8 cosets as rows.

The code is {00000, 10110, 01011, 11101}, with d = 3 and the check matrix with rows 10100, 11010, 01001. Each row is
a coset of the code: the leader, a word of least weight, comes first, and the entry under a codeword c is leader + c.
The leaders are taken by weight and then with position 1 as the lowest digit of a number, as StandardArray in
examples/D5/linear does. The program checks that the 32 words appear once each, that every row has one syndrome and
that the first six leaders are the only words of least weight in their cosets, while the last two are not.
"""

from itertools import product

from mhb.figlib import FULL, figure

CODE = ["00000", "10110", "01011", "11101"]
H = ["10100", "11010", "01001"]


def add(x, y):
    return "".join(str(int(a) ^ int(b)) for a, b in zip(x, y))


def syndrome(y):
    return "".join(str(sum(int(a) * int(b) for a, b in zip(r, y)) % 2) for r in H)


assert all(syndrome(c) == "000" for c in CODE)
ALL = sorted(("".join(w) for w in product("01", repeat=5)), key=lambda w: (w.count("1"), int(w[::-1], 2)))
ROWS, seen = [], set()
for w in ALL:
    if w not in seen:
        ROWS.append([add(w, c) for c in CODE])
        seen |= set(ROWS[-1])
assert len(ROWS) == 8 and len(seen) == 32
assert [r[0] for r in ROWS] == ["00000", "10000", "01000", "00100", "00010", "00001", "11000", "01100"]
assert all(len({syndrome(w) for w in r}) == 1 for r in ROWS) and len({syndrome(r[0]) for r in ROWS}) == 8
ONLY = [sum(w.count("1") == r[0].count("1") for w in r) == 1 for r in ROWS]
assert ONLY == [True] * 6 + [False] * 2
Y = "11011"
AT = next((i, r.index(Y)) for i, r in enumerate(ROWS) if Y in r)
assert AT == (1, 2)

ALT = ("A table with 8 rows of words of length 5. The first row is the code 00000, 10110, 01011, 11101. The first "
       "column, tinted, holds the leaders 00000, 10000, 01000, 00100, 00010, 00001, 11000 and 01100. A last column "
       "gives the syndrome of each row. The word 11011 in row 2 has a thick frame, and an arrow leads from it up to "
       "the codeword 01011 at the top of its column.")


@figure("d5-lcod-cosets", size=(FULL, 2.8), alt=ALT)
def cosets(c):
    w, h = 2.6, 0.9
    c.region([(0, h), (w, h), (w, -7 * h), (0, -7 * h)], color="accent", k=0.8)
    for i, r in enumerate(ROWS):
        for j, word in enumerate(r + [syndrome(r[0])]):
            x = w * j + (0.7 if j == 4 else 0)
            c.label((x + w / 2, h * (0.5 - i)), rf"\mathtt{{{word}}}", pos="center", size="footnotesize", gap=0)
    for i in range(9):
        c.segment((0, h * (1 - i)), (4 * w, h * (1 - i)), color="ink" if i == 1 else "light", width=0.9 if i == 1 else 0.4)
    c.segment((w, h), (w, -7 * h), color="ink", width=0.9)
    c.text((w / 2, h + 0.1), "leader", pos="above", size="scriptsize", color="muted")
    c.text((2.5 * w, h + 0.1), "the other words of the coset", pos="above", size="scriptsize", color="muted")
    c.text((4.5 * w + 0.7, h + 0.1), "syndrome", pos="above", size="scriptsize", color="muted")
    i, j = AT
    x0, y0 = w * j + 0.3, h * (1 - i)
    c.polygon([(x0, y0 - h + 0.08), (x0 + w - 0.6, y0 - h + 0.08), (x0 + w - 0.6, y0 - 0.08), (x0, y0 - 0.08)],
              color="ink", width=1.1)
    c.arrow((x0 + w - 0.45, y0 - h / 2), (x0 + w - 0.45, y0 + h / 2), color="ink", width=0.9)
