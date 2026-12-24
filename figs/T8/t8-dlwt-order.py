"""T8, Chapter 4, fig:dlwt-order. The exponents of A = [1+i] - [1-i] + [0] and A' = [i] + [-i], and their sums.

The program computes the product with the order by real part and then imaginary part, and checks that the leading exponent
1 + 2i is reached once and that the exponent 1 is reached twice and cancels.
"""

from collections import defaultdict

from mhb.figlib import figure

A, B = {(1, 1): 1, (1, -1): -1, (0, 0): 1}, {(0, 1): 1, (0, -1): 1}
SUMS = defaultdict(list)
for z, s in A.items():
    for w, t in B.items():
        SUMS[(z[0] + w[0], z[1] + w[1])].append(s * t)
assert max(A) == (1, 1) and max(B) == (0, 1) and max(SUMS) == (1, 2)
assert SUMS[(1, 2)] == [1] and SUMS[(1, 0)] == [1, -1]
assert {z: sum(v) for z, v in SUMS.items() if sum(v)} == {(1, 2): 1, (1, -2): -1, (0, 1): 1, (0, -1): 1}
NAME = {(1, 1): "1 + i", (1, -1): "1 - i", (0, 0): "0", (0, 1): "i", (0, -1): "-i", (1, 2): "1 + 2i", (1, -2): "1 - 2i",
        (1, 0): "1"}

ALT = ("Two panels in the complex plane. Left: dots at 1 + i, 1 - i and 0, squares at i and -i, with 1 + i and i in color. "
       "Right: points at i, -i, 1 - 2i, a hollow point at 1 and a colored point at 1 + 2i.")


@figure("t8-dlwt-order", size=(4.8, 2.6), panels=2, alt=ALT)
def plot(a, b):
    for c in (a, b):
        c.view(-0.9, 2.1, -2.4, 2.6)
        c.axes(-0.5, 1.8, -2.25, 2.25, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.05, zero="")
        c.helper((1, -2.25), (1, 2.25))
    for z in A:
        c = "accent" if z == max(A) else "ink"
        a.point(z, NAME[z], pos="below left" if z == (0, 0) else "right", color=c, r=2.2, size="footnotesize")
    for z in B:
        c = "accent" if z == max(B) else "ink"
        s = 0.075
        a.polygon([(z[0] - s, z[1] - s), (z[0] + s, z[1] - s), (z[0] + s, z[1] + s), (z[0] - s, z[1] + s)], fill=c, color=c,
                  width=0.5)
        a.label(z, NAME[z], pos="left", color=c, size="footnotesize", gap=4)
    for z, v in SUMS.items():
        c = "accent" if z == max(SUMS) else "ink"
        b.point(z, NAME[z], pos="left" if z[0] == 0 else "above right" if z == (1, 0) else "right", color=c,
                hollow=len(v) == 2, r=2.2, size="footnotesize")
