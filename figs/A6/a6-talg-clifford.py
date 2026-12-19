"""A6, Chapter 8, fig:talg-clifford. The products in Cl(R^2, -x^2 - y^2) and in the quaternions.

(a) The 4 by 4 table of products x y for x, y in 1, e_1, e_2, e_12, computed with the blade rule (the sign of the
pairs s > t, and e_i e_i = -1). (b) The table of 1, i, j, k from Hamilton's rules. The cells with a minus sign are in
the accent colour. The program computes both tables and checks that e_1 -> i, e_2 -> j, e_12 -> k matches them
cell by cell.
"""

from mhb.figlib import FULL, figure

Q = [-1, -1]
BLADES = [0b00, 0b01, 0b10, 0b11]
BNAME = {0b00: "1", 0b01: "e_1", 0b10: "e_2", 0b11: "e_{12}"}


def blade_mul(s, t):
    c = 1
    for i in range(len(Q)):
        if not t >> i & 1:
            continue
        if bin(s >> (i + 1)).count("1") % 2:
            c = -c
        if s >> i & 1:
            c *= Q[i]
    return c, s ^ t


HAM = {("1", u): (1, u) for u in "1ijk"}
HAM.update({(u, "1"): (1, u) for u in "1ijk"})
HAM.update({("i", "i"): (-1, "1"), ("j", "j"): (-1, "1"), ("k", "k"): (-1, "1"),
            ("i", "j"): (1, "k"), ("j", "i"): (-1, "k"), ("j", "k"): (1, "i"),
            ("k", "j"): (-1, "i"), ("k", "i"): (1, "j"), ("i", "k"): (-1, "j")})
TO_H = {0b00: "1", 0b01: "i", 0b10: "j", 0b11: "k"}
for s in BLADES:
    for t in BLADES:
        c, u = blade_mul(s, t)
        assert HAM[(TO_H[s], TO_H[t])] == (c, TO_H[u])

ALT = ("Two 4 by 4 tables side by side. Left: rows and columns 1, e 1, e 2, e 12, with entries such as e 1 times e 1 "
       "equals minus 1, e 1 times e 2 equals e 12, e 2 times e 1 equals minus e 12, and e 12 times e 12 equals minus "
       "1. Right: rows and columns 1, i, j, k with the quaternion products, such as i j equals k and j i equals "
       "minus k. The two tables match cell by cell, and the entries with a minus sign are in the accent colour.")

CW, RH = 0.75, 0.42


def table(c, names, cell):
    c.label((0, 0), r"\cdot", pos="center", size="footnotesize", color="muted")
    for j, n in enumerate(names):
        c.label((CW * (j + 1), 0), n, pos="center", size="footnotesize", color="muted")
        c.label((0, -RH * (j + 1)), n, pos="center", size="footnotesize", color="muted")
    c.segment((0.35, 0.25), (0.35, -RH * 4 - 0.2), color="muted", width=0.4)
    c.segment((-0.3, -0.21), (CW * 4 + 0.4, -0.21), color="muted", width=0.4)
    for i in range(4):
        for j in range(4):
            sign, name = cell(i, j)
            text = ("-" if sign < 0 else "") + name
            c.label((CW * (j + 1), -RH * (i + 1)), text, pos="center", size="footnotesize",
                    color="accent" if sign < 0 else "ink")


@figure("a6-talg-clifford", size=(FULL, 1.9), panels=2, alt=ALT)
def clifford(a, b):
    def left(i, j):
        sign, u = blade_mul(BLADES[i], BLADES[j])
        return sign, BNAME[u]

    def right(i, j):
        return HAM[("1ijk"[i], "1ijk"[j])]

    table(a, [BNAME[s] for s in BLADES], left)
    table(b, list("1ijk"), right)
