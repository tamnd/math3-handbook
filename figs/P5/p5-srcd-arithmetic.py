"""P5, Chapter 5, fig:srcd-arithmetic. The four refinements for the text abac.

The program refines the interval with exact fractions, computes the code word, and checks the numbers of the example.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, tint

P = {"a": Fraction(6, 10), "b": Fraction(3, 10), "c": Fraction(1, 10)}
TEXT = "abac"
F = {"a": Fraction(0), "b": Fraction(6, 10), "c": Fraction(9, 10)}
ROWS, lo, width = [], Fraction(0), Fraction(1)
for x in TEXT:
    ROWS.append((lo, width, x))
    lo, width = lo + F[x] * width, P[x] * width
assert (lo, lo + width) == (Fraction(4572, 10000), Fraction(468, 1000))
ELL = math.ceil(math.log2(1 / width)) + 1
K = math.ceil(lo * 2 ** ELL)
WORD = format(K, f"0{ELL}b")
CODE = (Fraction(K, 2 ** ELL), Fraction(K + 1, 2 ** ELL))
assert WORD == "01110110" and lo <= CODE[0] and CODE[1] <= lo + width
WIDE, TALL, GAP = 9.0, 0.5, 1.05


def number(v):
    return f"{float(v):g}"


ALT = ("Four bars of the same length, one below the other. Each is cut in the proportions 0.6, 0.3 and 0.1 into pieces for "
       "a, b and c. The rows are the interval from 0 to 1, the interval of a from 0 to 0.6, of ab from 0.36 to 0.54, and "
       "of aba from 0.36 to 0.468. The shaded pieces are a, b, a and c. Thin lines lead from the ends of a shaded piece to "
       "the ends of the next bar. Below the last bar a short thick bar with the word 01110110 lies under the shaded piece "
       "c.")


@figure("p5-srcd-arithmetic", size=(FULL, 2.9), alt=ALT)
def arithmetic(c):
    for i, (start, w, x) in enumerate(ROWS):
        y = -GAP * i
        for z in P:
            x0, x1 = WIDE * float(F[z]), WIDE * float(F[z] + P[z])
            c.polygon([(x0, y), (x1, y), (x1, y + TALL), (x0, y + TALL)], color="ink", width=0.8,
                      fill=tint("accent", 0.6) if z == x else None)
            c.label(((x0 + x1) / 2, y + TALL / 2), z, pos="center", size="footnotesize")
        c.label((-0.15, y + TALL / 2), TEXT[:i] or r"\text{start}", pos="left", size="footnotesize")
        c.label((WIDE + 0.15, y + TALL / 2), rf"[{number(start)}, {number(start + w)})", pos="right", size="footnotesize")
        if i + 1 < len(ROWS):
            c.construction((WIDE * float(F[x]), y), (0, y - GAP + TALL))
            c.construction((WIDE * float(F[x] + P[x]), y), (WIDE, y - GAP + TALL))
    start, w, _ = ROWS[-1]
    x0, x1 = (WIDE * float((v - start) / w) for v in CODE)
    y = -GAP * 3 - 0.3
    c.polygon([(x0, y - 0.08), (x1, y - 0.08), (x1, y + 0.08), (x0, y + 0.08)], color="accent", width=0.6, fill="accent")
    c.label((x0, y), r"\mathtt{" + WORD + "}", pos="left", size="footnotesize")
