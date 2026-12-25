"""A10, Chapter 1, fig:chcx-anatomy. Coboundaries and cocycles inside three terms of a complex.

Each term C^i is a bar. From the bottom: B^i, then the part Z^i / B^i = H^i, then the part C^i / Z^i, which d maps
isomorphically onto B^{i+1}. The heights are the dimensions of a complex of vector spaces, so that the height of the
upper part of C^i is the height of B^{i+1}. The program checks this and the Euler characteristic.
"""

from mhb.figlib import FULL, figure

B = [2, 3, 2, 3]       # dim B^i for i = 0..3
H = [1, 2, 1]          # dim H^i
C = [B[i] + H[i] + B[i + 1] for i in range(3)]
assert C == [6, 7, 6]
# the sequence with the missing parts B^0 and B^3 at the ends counts as in prop:chcx-euler
assert C[0] - C[1] + C[2] == H[0] - H[1] + H[2] + B[0] + B[3]

ALT = ("Three tall bars, for the terms of degree i minus 1, i and i plus 1. Each bar has a lower part, the "
       "coboundaries, a colored middle part, the cohomology, and an upper part. A thick line beside the middle bar "
       "shows that the lower and the middle part together are the cocycles. Dashed lines go from the upper part of "
       "each bar to the lower part of the next bar, which has the same height, and an arrow d runs between the bars.")

U = 0.3
W = 0.7
X = [0.0, 2.3, 4.6]
NAMES = ["{i-1}", "i", "{i+1}"]


@figure("a10-chcx-anatomy", size=(FULL, 2.7), alt=ALT)
def anatomy(c):
    for k, x in enumerate(X):
        b, h, top = B[k] * U, (B[k] + H[k]) * U, C[k] * U
        c.region([(x, b), (x + W, b), (x + W, h), (x, h)], color="accent")
        c.polygon([(x, 0), (x + W, 0), (x + W, top), (x, top)], color="ink", width=0.7)
        c.segment((x, b), (x + W, b), color="ink", width=0.5)
        c.segment((x, h), (x + W, h), color="ink", width=0.5)
        c.label((x + W / 2, b / 2), f"B^{NAMES[k]}", pos="center", size="footnotesize")
        c.label((x + W / 2, (b + h) / 2), f"H^{NAMES[k]}", pos="center", size="footnotesize")
        c.label((x + W / 2, top + 0.2), f"C^{NAMES[k]}", pos="center")
        if k < 2:
            nx = X[k + 1]
            c.segment((x + W, h), (nx, 0), color="muted", width=0.5, dash="dashed")
            c.segment((x + W, top), (nx, B[k + 1] * U), color="muted", width=0.5, dash="dashed")
            c.arrow((x + W + 0.12, (h + top) / 2), (nx - 0.12, B[k + 1] * U / 2), color="accent", width=0.8,
                    label="d", pos="above", at=0.5)
    c.segment((X[1] - 0.12, 0), (X[1] - 0.12, (B[1] + H[1]) * U), color="ink", width=0.9)
    c.label((X[1] - 0.16, (B[1] + H[1]) * U - 0.12), "Z^i", pos="left", size="footnotesize")
