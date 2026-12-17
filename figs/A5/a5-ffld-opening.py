"""A5, Chapter 5, fig:ffld-opening. The multiplication table of F_8 = F_2[x]/(x^3 + x + 1).

alpha is the class of x. Its powers 1, alpha, ..., alpha^6 are the seven nonzero elements, and alpha^7 = 1. The rows
and columns are 0, 1, alpha, ..., alpha^6, and the entry in row alpha^i and column alpha^j is alpha^(i + j mod 7).
Each cell is shaded by its exponent, so the table is a cyclic shift: each row is the row above moved one place to
the left. The program builds F_8 from bit masks, checks that alpha has order 7 and checks every entry.
"""

from mhb.figlib import figure, tint

F = 0b1011  # x^3 + x + 1


def mul(a, b, f=F, n=3):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> n & 1:
            a ^= f
    return r


POW = [1]
for _ in range(6):
    POW.append(mul(POW[-1], 0b010))
assert sorted(POW) == list(range(1, 8))  # alpha generates F_8^x
assert mul(POW[-1], 0b010) == 1  # alpha^7 = 1
assert POW[3] == 0b011  # alpha^3 = alpha + 1
LOG = {v: k for k, v in enumerate(POW)}
ELEMS = [0] + POW  # the order of the rows and columns
for i in range(7):
    for j in range(7):
        assert LOG[mul(POW[i], POW[j])] == (i + j) % 7

ALT = ("An 8 by 8 table. The rows and the columns are 0, 1, alpha, alpha squared and so on up to alpha to the sixth. "
       "The first row and column are all 0. Each other entry is alpha to the power i plus j modulo 7, and its cell "
       "is shaded by that exponent, from light for 1 to dark for alpha to the sixth. The shades run in diagonal "
       "bands, and each row is the row above shifted one place to the left.")


def name(k):
    return "0" if k is None else ("1" if k == 0 else (r"\alpha" if k == 1 else rf"\alpha^{k}"))


@figure("a5-ffld-opening", size=(3.6, 3.5), alt=ALT)
def table(c):
    keys = [None] + list(range(7))
    s = 1.0
    for r, a in enumerate(keys):
        y = -(r + 1) * s
        c.label((-0.5 * s, y + 0.5 * s), name(a), pos="center", size="footnotesize")
        c.label(((r + 1) * s - 0.5 * s + 0 * s, 0.5 * s), name(a), pos="center", size="footnotesize")
        for col, b in enumerate(keys):
            x = col * s
            if a is None or b is None:
                k, fill = None, "white"
            else:
                k = LOG[mul(POW[a], POW[b])]
                fill = tint("accent", 0.88 - 0.11 * k)
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color="muted", width=0.4)
            c.label((x + 0.5 * s, y + 0.5 * s), name(k), pos="center", size="footnotesize",
                    color="white" if k is not None and k >= 5 else "ink")
    c.segment((0, 0), (8 * s, 0), color="ink", width=0.8)
    c.segment((0, 0), (0, -8 * s), color="ink", width=0.8)
    c.label((-0.5 * s, 0.5 * s), r"\cdot", pos="center")
