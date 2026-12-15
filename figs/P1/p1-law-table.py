"""P1, Chapter 5, fig:dl-law-table. The six classic discrete laws and the links between them.

Boxes for Ber, Bin, Poisson (middle row), Hyp (top) and Geom, NegBin (bottom). Solid arrows: sums of independent copies
(Ber to Bin, Geom to NegBin, Poisson to itself). Dashed arrows: limits (Hyp to Bin as N grows, Bin to Poisson as
np -> lambda). The special cases Ber = Bin(1, p) and Geom = NegBin(1, p) are written under their boxes. The program
checks the two limits and the sum rule for Poisson numerically.
"""

import math
from math import comb

from mhb.figlib import FULL, figure, style

# Hyp(N, N/2, 4) at k = 2 tends to Bin(4, 1/2) at k = 2.
assert abs(comb(5000, 2) * comb(5000, 2) / comb(10000, 4) - comb(4, 2) / 16) < 1e-3
# Bin(n, 3/n) at k = 1 tends to Poisson(3) at k = 1.
assert abs(10000 * 3e-4 * (1 - 3e-4) ** 9999 - 3 * math.exp(-3)) < 1e-3
# Poisson(1) + Poisson(2) at 2 equals Poisson(3) at 2.
po = [lambda k, m=m: math.exp(-m) * m ** k / math.factorial(k) for m in (1, 2, 3)]
assert abs(sum(po[0](j) * po[1](2 - j) for j in range(3)) - po[2](2)) < 1e-12

ALT = ("A diagram of six boxes. In the middle row Ber, Bin and Poisson from left to right; Hyp above Bin; Geom and "
       "NegBin in the bottom row. Solid arrows from Ber to Bin labelled sum of n, from Geom to NegBin labelled sum "
       "of r, and a loop on Poisson labelled sums. Dashed arrows from Hyp down to Bin labelled N to infinity and from "
       "Bin to Poisson labelled np to lambda. A thin line joins Bin and NegBin, labelled same trials.")

W, HB = 1.9, 0.62
BOX = {"Ber": (0, 1.7), "Bin": (3.4, 1.7), "Poisson": (6.8, 1.7), "Hyp": (3.4, 3.4), "Geom": (0, 0),
       "NegBin": (3.4, 0)}
TEXT = {"Ber": r"\operatorname{Ber}(p)", "Bin": r"\operatorname{Bin}(n, p)", "Poisson": r"\operatorname{Poisson}(\lambda)",
        "Hyp": r"\operatorname{Hyp}(N, K, n)", "Geom": r"\operatorname{Geom}(p)", "NegBin": r"\operatorname{NegBin}(r, p)"}


@figure("p1-law-table", size=(FULL, 2.6), aspect="equal", alt=ALT)
def table(c):
    for name, (x, y) in BOX.items():
        w = W + (0.35 if name in ("Hyp", "NegBin", "Poisson") else 0)
        c.rounded_rect(x - w / 2, y - HB / 2, x + w / 2, y + HB / 2, 0.12, color="ink", width=style.VECTOR)
        c.label((x, y), TEXT[name], pos="center", size="footnotesize")
    g = 1.18
    c.arrow((0 + W / 2, 1.7), (3.4 - g, 1.7), label=r"\text{sum of } n", at=0.5, pos="above")
    c.arrow((0 + W / 2, 0), (3.4 - g, 0), label=r"\text{sum of } r", at=0.5, pos="above")
    c.arrow((3.4 + g, 1.7), (6.8 - g, 1.7), dash="dashed", label=r"np \to \lambda", at=0.5, pos="above")
    c.arrow((3.4, 3.4 - HB / 2), (3.4, 1.7 + HB / 2), dash="dashed", label=r"N \to \infty", at=0.5, pos="right")
    c.segment((3.4, 1.7 - HB / 2), (3.4, HB / 2), color="muted", width=style.GRID)
    c.text((3.45, 0.85), "same trials", pos="right", size="scriptsize", color="muted")
    c.arc((6.8, 1.7 + HB / 2 + 0.05), 0.32, 0, 180, color="ink", width=style.VECTOR, arrow="->")
    c.text((6.8, 2.45), "sums", pos="above", size="scriptsize")
    c.label((0, 1.7 - HB / 2), r"= \operatorname{Bin}(1, p)", pos="below", size="scriptsize")
    c.label((0, -HB / 2), r"= \operatorname{NegBin}(1, p)", pos="below", size="scriptsize")
