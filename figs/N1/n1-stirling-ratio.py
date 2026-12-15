"""N1, Chapter 12, fig:tech-stirling-ratio. Stirling's ratio and its upper bound.

The ratios n! / (sqrt(2 pi n) (n/e)^n) for n = 1, ..., 20 as dots, and the curve exp(1/(12x)) dashed. The program
checks that the ratios decrease, lie between 1 and the bound, and have the values of the caption.
"""

import math

from mhb.figlib import WIDE, figure, style


def ratio(n):
    return math.factorial(n) / (math.sqrt(2 * math.pi * n) * (n / math.e) ** n)


R = [ratio(n) for n in range(1, 21)]
assert all(R[i] > R[i + 1] > 1 for i in range(19))
assert all(R[n - 1] <= math.exp(1 / (12 * n)) for n in range(1, 21))
assert abs(R[0] - math.e / math.sqrt(2 * math.pi)) < 1e-12 and abs(R[0] - 1.0844) < 1e-4
assert abs(R[9] - 1.00837) < 1e-5


@figure("n1-stirling-ratio", size=(WIDE, 2.0), aspect="auto", alt="Dots for the ratio of n factorial to Stirling's estimate for n from 1 to 20. They start at about 1.084 and fall toward the line at height 1, just under a dashed curve e to the power 1 over 12 n.")
def stirling_ratio(c):
    def Y(r):
        """The height of a ratio r: the axis shows 1 + y/100, so that the range 1 to 1.1 is readable."""
        return 100 * (r - 1)

    c.axes(0, 21, 0, 10, xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20], yticks=[0, 5, 10], yticklabels=[r"$1$", r"$1.05$", r"$1.10$"], zero="")
    c.function(lambda x: Y(math.exp(1 / (12 * x))), 0.95, 20.5, color="muted", dash="dashed")
    for n in range(1, 21):
        c.point((n, Y(R[n - 1])), r=1.4)
    c.label((3, Y(math.exp(1 / 36))), r"e^{1/(12n)}", pos="above right", size="footnotesize")
    c.label((10, Y(R[9])), r"n!/\big(\sqrt{2\pi n}\,(n/e)^n\big)", pos="above right", size="footnotesize")
