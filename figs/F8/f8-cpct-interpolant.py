"""F8, Chapter 2, fig:cpct-interpolant. Two languages with their common part, and an interpolant.

The program checks the example on finite sets: if P has at least 3 elements, then for each set Q two elements of P
agree about Q, and for 2 elements some Q separates them.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

for size in range(6):
    always = all(any(q[i] == q[j] for i in range(size) for j in range(i)) for q in product((0, 1), repeat=size))
    assert always == (size >= 3)
L1, L2 = {"<", "P"}, {"P", "Q"}
assert L1 & L2 == {"P"}

ALT = ("Two frames that overlap. The left frame, the first language, contains the symbol for the order, the right "
       "frame, the second language, contains Q, and P is in the common part. Below them stand sigma, theta and tau, "
       "with the sign for consequence between them. Theta is below the common part.")


@figure("f8-cpct-interpolant", size=(FULL * 0.85, 1.9), alt=ALT)
def interpolant(c):
    left, right = (0, 0, 5.4, 1.7), (3.4, 0, 8.8, 1.7)
    c.rounded_rect(*left, 0.18, color="ink", width=0.8, fill=tint("accent", 0.94))
    c.rounded_rect(*right, 0.18, color="ink", width=0.8, fill=tint("accent", 0.94))
    c.rounded_rect(right[0], 0, left[2], 1.7, 0.18, color="accent", width=0.9, fill=tint("accent", 0.8))
    c.label((left[0], left[3]), r"\mathcal{L}_1", pos="above right", size="small", gap=3)
    c.label((right[2], right[3]), r"\mathcal{L}_2", pos="above left", size="small", gap=3)
    c.label((4.4, 1.7), r"\mathcal{L}_1 \cap \mathcal{L}_2", pos="above", size="small", gap=3, color="accent")
    c.label((1.7, 0.85), "<", pos="center")
    c.label((4.4, 0.85), "P", pos="center", color="accent")
    c.label((7.1, 0.85), "Q", pos="center")
    for x, s, col in ((1.7, r"\sigma", "ink"), (4.4, r"\theta", "accent"), (7.1, r"\tau", "ink")):
        c.label((x, -0.6), s, pos="center", color=col)
    for x in (3.05, 5.75):
        c.label((x, -0.6), r"\models", pos="center")
