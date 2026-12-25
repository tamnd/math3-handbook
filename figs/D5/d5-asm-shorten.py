"""D5, Chapter 11, fig:asm-shorten. The punctured code and the shortened dual of the [7, 4, 3] code for T = {1, 2}.

A word is in the code if the numbers of its nonzero positions have the binary sum zero. The program computes the 16
codewords and the 8 words of the dual code. It checks that the two dual words that are 0 on T are, after the deletion,
exactly the words that are orthogonal to the punctured code.
"""

from functools import reduce
from itertools import product

from mhb.figlib import FULL, figure, tint

WORDS = list(product((0, 1), repeat=7))
CODE = [w for w in WORDS if reduce(lambda a, b: a ^ b, (j + 1 for j in range(7) if w[j]), 0) == 0]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y)) % 2


DUAL = [w for w in WORDS if all(dot(w, c) == 0 for c in CODE)]
KEPT = [w for w in DUAL if w[:2] == (0, 0)]
assert len(CODE) == 16 and len(DUAL) == 8 and {sum(w) for w in DUAL} == {0, 4}
assert [w[2:] for w in KEPT] == [x for x in product((0, 1), repeat=5) if all(dot(x, c[2:]) == 0 for c in CODE)]
assert [w[2:] for w in KEPT] == [(0,) * 5, (0, 1, 1, 1, 1)]

ALT = ("Left: the 16 codewords of length 7 in two blocks of 8 rows. The columns 1 and 2 are gray, and the columns 3 to 7 "
       "are white. Right: the 8 words of the dual code. The words 0000000 and 0001111 are 0 in the columns 1 and 2. Their "
       "letters in the columns 3 to 7 have a colored ground. The other six rows are gray.")


def block(c, x0, words, tone):
    for i, w in enumerate(words):
        for j, a in enumerate(w):
            p, y = x0 + j, -i
            c.polygon([(p, y), (p + 1, y), (p + 1, y + 1), (p, y + 1)], color="muted", width=0.4, fill=tone(w, j)[0])
            c.label((p + 0.5, y + 0.5), str(a), pos="center", size="footnotesize", gap=0, color=tone(w, j)[1])
    for j in range(7):
        c.label((x0 + j + 0.5, 1.05), str(j + 1), pos="above", size="scriptsize", color="accent" if j < 2 else "muted")


@figure("d5-asm-shorten", size=(FULL, 2.15), aspect="equal", panels=2, share=False, ratios=(2.25, 1), alt=ALT)
def shorten(left, right):
    def code(w, j):
        return ("light", "muted") if j < 2 else ("white", "ink")

    def dual(w, j):
        return (tint("accent", 0.75), "ink") if w in KEPT and j >= 2 else ("light", "muted")

    block(left, 0, CODE[:8], code)
    block(left, 8.6, CODE[8:], code)
    block(right, 0, DUAL, dual)
    left.caption = "$C$"
    right.caption = r"$C^{\perp}$"
