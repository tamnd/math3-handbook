"""D14, Chapter 9, fig:barr-random. A random oracle on the words x 1^j 0^(3-j).

The program checks that exactly one row is full, and the number of the text for no full row.
"""

from math import isclose

from mhb.figlib import figure, tint

A = {0: "101", 1: "010", 2: "110", 3: "001", 4: "111", 5: "100", 6: "011", 7: "000"}
assert [x for x in A if A[x] == "111"] == [4]
assert isclose((7 / 8) ** 8, 0.3436, abs_tol=5e-5) and isclose((1 - 2 ** -10) ** 1024, 0.36770, abs_tol=5e-6)

ALT = ("A grid with eight rows for the words x from 000 to 111 and three columns with the endings 100, 110 and 111. Filled cells are in A. "
       + " ".join(f"Row {x:03b} has {A[x].count('1')} filled." for x in A) + " Row 100 is framed and has the word witness at its right.")


@figure("d14-barr-random", size=(2.9, 2.6), alt=ALT)
def draw(c):
    for j, e in enumerate(("100", "110", "111")):
        c.label((j * 1.3 + 0.65, 8.45), rf"\mathtt{{{e}}}", pos="center", size="small")
    for x, row in A.items():
        y = 7.5 - x
        c.label((-0.7, y), rf"\mathtt{{{x:03b}}}", pos="center", size="small")
        for j, b in enumerate(row):
            c.polygon([(j * 1.3, y - 0.5), (j * 1.3 + 1.3, y - 0.5), (j * 1.3 + 1.3, y + 0.5), (j * 1.3, y + 0.5)], color="muted",
                      fill=tint("accent", 0.45) if b == "1" else "white")
    c.polygon([(0, 3), (3.9, 3), (3.9, 4), (0, 4)], color="ink", width=1.6)
    c.text((4.75, 3.5), "witness", size="small")
    c.label((-0.7, 8.45), "x", pos="center", size="small")
    c.view(-1.4, 5.8, -0.2, 8.9)
