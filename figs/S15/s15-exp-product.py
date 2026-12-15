"""S15, Chapter 1, fig:exp-product.

The product 2^3 * 2^4 as one row of 7 boxes with the factor 2 in each: 3 shaded boxes for 2^3 and 4 white boxes for
2^4, braces above for the two powers and a brace below for all 3 + 4 = 7 factors.
"""
from mhb.figlib import WIDE, figure, style

M, N = 3, 4
assert 2 ** M * 2 ** N == 2 ** (M + N) == 128
S = 1.0     # the step from one box to the next
B = 0.62    # the side of a box


@figure("s15-exp-product", size=(WIDE, 1.5), alt="Seven boxes in a row, each with the number 2. A brace over the first three says 2 to the 3, a brace over the last four says 2 to the 4, and a brace under all seven says 2 to the 7.")
def product(c):
    for k in range(M + N):
        x = k * S
        shade = "accent!30" if k < M else None
        c.polygon([(x, 0), (x + B, 0), (x + B, B), (x, B)], fill=shade, color="accent" if k < M else "ink",
                  width=style.VECTOR)
        c.label((x + B / 2, B / 2), "2", pos="center")
        if k < M + N - 1:
            c.label((x + (B + S) / 2, B / 2), r"\cdot", pos="center")
    c.brace((0, B + 0.12), ((M - 1) * S + B, B + 0.12), "2^3", color="accent")
    c.brace((M * S, B + 0.12), ((M + N - 1) * S + B, B + 0.12), "2^4")
    c.brace(((M + N - 1) * S + B, -0.12), (0, -0.12), r"3 + 4 = 7 \text{ factors: } 2^7")
