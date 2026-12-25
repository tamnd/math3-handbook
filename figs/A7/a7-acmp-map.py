"""A7, Chapter 8, fig:acmp-map. How the results of the chapter depend on one another.

Boxes: filtrations, completion, lifting roots, the Artin-Rees lemma, exactness, Noetherian completion, Krull
intersection, tensor product. The program checks that the arrows have no cycle, and tests the two consequences of the
Artin-Rees lemma on Z with I = (2) and N = (12): the shift 2, and an intersection of powers that is zero.
"""

from math import lcm

from mhb.figlib import FULL, figure, tint

assert all(lcm(12, 2 ** n) == 2 ** (n - 2) * 12 for n in range(2, 20))   # N ∩ I^n = I^(n-2) N
assert all(any(a % 2 ** n for n in range(12)) for a in range(1, 1000))   # no a > 0 lies in all the powers of (2)

X, Y, W, H = (0.0, 2.0, 4.0), (0.0, -0.95, -1.9), 1.62, 0.42
BOX = {"filtrations": (0, 0), "completion": (1, 0), "lifting roots": (2, 0), "Artin-Rees lemma": (0, 1),
       "exactness": (1, 1), "Noetherian completion": (2, 1), "Krull intersection": (0, 2), "tensor product": (1, 2)}
ARROWS = [("filtrations", "completion"), ("completion", "lifting roots"), ("filtrations", "Artin-Rees lemma"),
          ("Artin-Rees lemma", "exactness"), ("completion", "exactness"), ("completion", "Noetherian completion"),
          ("Artin-Rees lemma", "Krull intersection"), ("exactness", "tensor product")]
ORDER = list(BOX)
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ARROWS)   # so there is no cycle

ALT = ("Eight boxes. Filtrations leads to completion and to the Artin-Rees lemma. Completion leads to lifting roots, to "
       "Noetherian completion and to exactness. The Artin-Rees lemma, with a thick border, leads to exactness and to "
       "Krull intersection. Exactness leads to tensor product.")
COL = "accent"


@figure("a7-acmp-map", size=(FULL * 0.95, 2.1), alt=ALT)
def chapter_map(c):
    for words, (i, j) in BOX.items():
        x, y = X[i], Y[j]
        main = words == "Artin-Rees lemma"
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.1, color=COL if main else tint(COL, 0.35),
                       width=1.4 if main else 0.7)
        c.text((x, y), words, pos="center", size="footnotesize")
    for a, b in ARROWS:
        (i, j), (p, q) = BOX[a], BOX[b]
        if j == q:
            s, t = (X[i] + W / 2 + 0.04, Y[j]), (X[p] - W / 2 - 0.04, Y[q])
        elif i == p:
            s, t = (X[i], Y[j] - H / 2 - 0.04), (X[p], Y[q] + H / 2 + 0.04)
        else:
            s, t = (X[i] + W / 2 - 0.1, Y[j] - H / 2 - 0.04), (X[p] - W / 2 + 0.1, Y[q] + H / 2 + 0.04)
        c.arrow(s, t, color=COL, width=0.8)
