"""D7, Chapter 9, fig:capm-distribution. The numbers of monomials in 12 variables with exponents at most 2, by degree: the
coefficients of (1 + t + t^2)^12. Checked: they add up to 3^12, are symmetric, and the part up to degree 8 is M(12) = 57720."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

C = [1]
for _ in range(12):
    C = [sum(C[i - j] for j in range(3) if 0 <= i - j < len(C)) for i in range(len(C) + 2)]
assert len(C) == 25 and sum(C) == 3**12 and C == C[::-1]
assert sum(C[:9]) == 57720 and max(C) == C[12] == 73789

ALT = ("Twenty-five bars for the degrees 0 to 24 in the shape of a bell with the top at 12. The bars from 0 to 8 are filled and "
       "are a small part of the whole.")


@figure("d7-capm-distribution", size=(FULL, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-0.8, 25, 0, 80, xlabel="k", ylabel="", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[0, 20, 40, 60, 80],
           origin=(-0.8, 0), over=0)
    for k, v in enumerate(C):
        h = v / 1000
        box = [(k - 0.4, 0), (k + 0.4, 0), (k + 0.4, h), (k - 0.4, h)]
        if k <= 8:
            c.region(box, color="accent", k=0.3)
        c.polygon(box, color="ink", width=style.CTRL)
