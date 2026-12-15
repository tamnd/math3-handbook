"""S18, Chapter 2, fig:rtx-quarters (04-rtx-unit-fractions.md).

Exponents 0, 1/4, 1/2, 3/4, 1 in equal steps above; the powers of 16 at them, 1, 2, 4, 8, 16, below. Each step of
1/4 in the exponent multiplies the power by 16^(1/4) = 2.
"""
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

EXPS = [Fr(k, 4) for k in range(5)]
VALS = [1, 2, 4, 8, 16]
assert all(abs(16 ** float(e) - v) < 1e-12 for e, v in zip(EXPS, VALS))
assert all(VALS[i + 1] == 2 * VALS[i] for i in range(4))
TEX = ["0", r"\tfrac{1}{4}", r"\tfrac{1}{2}", r"\tfrac{3}{4}", "1"]
D = 2.4  # the distance between the columns


@figure("s18-rtx-quarters", size=(FULL, 1.6), aspect="equal", alt="A row of exponents 0, one quarter, one half, three quarters and 1 with arrows labelled plus one quarter between them. Below each, the power of 16: 1, 2, 4, 8 and 16, with arrows labelled times 2 between them.")
def quarters(c):
    c.text((-1.0, 1.2), "exponent", pos="left")
    c.text((-1.0, 0), "power of 16", pos="left")
    for i in range(5):
        x = i * D
        c.label((x, 1.2), TEX[i], pos="center")
        c.label((x, 0), str(VALS[i]), pos="center")
        c.arrow((x, 0.95), (x, 0.3), color="muted")
        if i < 4:
            c.arrow((x + 0.4, 1.2), (x + D - 0.4, 1.2), color="muted", label=r"+\tfrac{1}{4}", at=0.5, pos="above")
            c.arrow((x + 0.4, 0), (x + D - 0.4, 0), color="accent", label=r"\times 2", at=0.5, pos="below")
