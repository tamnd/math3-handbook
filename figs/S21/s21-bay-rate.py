"""S21, Chapter 10, fig:bay-rate (02-bay-rule.md).

P(I | T) = 0.9 p / (0.9 p + 0.05 (1 - p)) against the base rate p from 0 to 0.5, for sensitivity 90% and
specificity 95%. At p = 0.01 it is 90/585 = 2/13, and at p = 0.1 it is 2/3.
"""
from fractions import Fraction as F

from mhb.figlib import WIDE, figure


def post(p):
    return 0.9 * p / (0.9 * p + 0.05 * (1 - p))


def post_exact(p):
    return F(9, 10) * p / (F(9, 10) * p + F(1, 20) * (1 - p))


assert post_exact(F(1, 100)) == F(2, 13) and post_exact(F(1, 10)) == F(2, 3)


@figure("s21-bay-rate", size=(WIDE, 2.2), aspect="auto", alt="A graph of the probability of the illness after a positive result against the base rate, from 0 to 0.5. The curve starts at 0, rises steeply to two thirds at the base rate 0.1, and then rises slowly to about 0.95 at 0.5. Points mark the base rates 0.01 and 0.1.")
def rate(c):
    c.axes(0, 0.5, 0, 1, xlabel=r"P(I)", ylabel=r"P(I \mid T)", xticks=[0.1, 0.2, 0.3, 0.4, 0.5],
           yticks=[0.5, 1], grid=True, over=0.03)
    c.function(post, 0, 0.5, n=400)
    for p, lab in ((0.01, r"\tfrac{2}{13}"), (0.1, r"\tfrac{2}{3}")):
        c.point((p, post(p)), lab, pos="right" if p < 0.05 else "below right")
