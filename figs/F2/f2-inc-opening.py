"""F2, Chapter 11, fig:inc-opening. Gödel numbering in two rows: a formula becomes a sequence of symbol numbers and
then one number, and a derivation becomes a code of codes, whose entries are the rule, the label, the number of the
conclusion and the codes of the premises.

The program checks the symbol numbers of the formula and that its code has 45 digits.
"""

from mhb.figlib import FULL, figure, tint

CODE = {"¬": 2, "=": 9, "S": 13, "x": 17, "0": 12}
STRING = ["¬", "=", "S", "x", "0"]
PRIMES = [2, 3, 5, 7, 11]
NUMS = [CODE[s] for s in STRING]
assert NUMS == [2, 9, 13, 17, 12]
VALUE = 1
for p, a in zip(PRIMES, NUMS):
    VALUE *= p ** (a + 1)
assert len(str(VALUE)) == 45

ALT = ("Two rows of three boxes joined by arrows. Top row: the formula not S(x) = 0; the sequence of symbol numbers "
       "2, 9, 13, 17, 12; the number 2 to the 3 times 3 to the 10 times 5 to the 14 times 7 to the 18 times 11 to "
       "the 13, with 45 digits. Bottom row: a derivation D with premises D1 and D2 and conclusion phi; the sequence "
       "of rule number j, label n, the number of phi and the codes of D1 and D2; one number.")

H_IN = 1.45
XS = [1.9, 6.0, 10.6]
WS = [3.2, 3.6, 4.6]
assert all(XS[i] + WS[i] / 2 + 0.3 < XS[i + 1] - WS[i + 1] / 2 for i in range(2))


def box(c, x, y, w, h, tex, accent=False):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.15, color="accent" if accent else "muted",
                   width=0.6, fill=tint("accent", 0.88) if accent else None)
    c.label((x, y), tex, pos="center", size="footnotesize")


@figure("f2-inc-opening", size=(FULL, H_IN), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    rows = [
        (2.55, [r"\neg (S(x) = 0)", r"\langle 2, 9, 13, 17, 12 \rangle",
                r"2^{3} \cdot 3^{10} \cdot 5^{14} \cdot 7^{18} \cdot 11^{13}"]),
        (0.8, [r"\dfrac{D_1 \quad D_2}{\varphi}\ j", r"\langle j, n, \ulcorner \varphi \urcorner, \ulcorner D_1 "
               r"\urcorner, \ulcorner D_2 \urcorner \rangle", r"\ulcorner D \urcorner \in \mathbb{N}"]),
    ]
    for y, texs in rows:
        for i, (x, w, t) in enumerate(zip(XS, WS, texs)):
            box(c, x, y, w, 1.0 if y < 1.5 else 0.75, t, accent=(i == 2))
        for i in range(2):
            c.arrow((XS[i] + WS[i] / 2 + 0.05, y), (XS[i + 1] - WS[i + 1] / 2 - 0.05, y), color="muted", width=0.6)
    c.text((XS[0], 3.2), "formula", size="scriptsize", color="muted")
    c.text((XS[1], 3.2), "symbol numbers", size="scriptsize", color="muted")
    c.text((XS[2], 3.2), "one number", size="scriptsize", color="muted")
