"""F2, Chapter 11, fig:inc-beta. The sequence 3, 1, 4, 1, 5 coded by c = 763101 and d = 6: the i-th entry is the
remainder of c divided by 1 + (i + 1) d.

The program checks the moduli, the remainders, and that c is the least number with these remainders.
"""

from math import prod

from mhb.figlib import FULL, figure, tint

C, D = 763101, 6
SEQ = [3, 1, 4, 1, 5]
MODS = [1 + (i + 1) * D for i in range(len(SEQ))]
assert MODS == [7, 13, 19, 25, 31]
assert [C % m for m in MODS] == SEQ
assert C < prod(MODS)

ALT = ("Left: a box with c = 763101 and d = 6. Five arrows lead from it to five lines of text on the right, one for "
       "each i from 0 to 4. Line i shows the division by the modulus 1 + (i + 1) d, which is 7, 13, 19, 25, 31, and "
       "the remainder beta(c, d, i), which is 3, 1, 4, 1, 5.")

H_IN = 1.75
YS = [3.55, 2.8, 2.05, 1.3, 0.55]


@figure("f2-inc-beta", size=(FULL, H_IN), alt=ALT)
def beta(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    c.rounded_rect(0.2, 1.6, 3.4, 2.7, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.label((1.8, 2.35), r"c = 763\,101", pos="center", size="footnotesize")
    c.label((1.8, 1.9), r"d = 6", pos="center", size="footnotesize")
    for i, (y, m, a) in enumerate(zip(YS, MODS, SEQ)):
        c.arrow((3.5, 2.05), (6.0, y), color="muted", width=0.5)
        c.label((6.2, y), rf"c \bmod {m} = {a}", pos="right", size="footnotesize", gap=0)
        c.label((10.4, y), rf"\beta(c, d, {i}) = {a}", pos="right", size="footnotesize", gap=0, color="accent")
        c.text((10.0, y), "so", size="scriptsize", color="muted")
    c.label((7.4, 4.0), r"\text{modulus } 1 + (i + 1) d", pos="center", size="scriptsize", color="muted")
