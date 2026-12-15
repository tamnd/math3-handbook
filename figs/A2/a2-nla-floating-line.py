"""A2, Chapter 14, fig:nla-floating-line. A toy floating point system with three binary digits.

The positive numbers (1.d1d2)_2 * 2^e with e = -2, ..., 2 are drawn on a line from 0 to 8. In each binade [2^e, 2^(e+1))
there are four numbers with the spacing 2^(e-2), so the gaps double from binade to binade. The machine epsilon of this
system is the gap after 1, epsilon = 2^-2, and the unit roundoff is u = epsilon / 2 = 1/8. The program checks that the
relative gap (gap / x) of each number lies between epsilon / 2 and epsilon, and that rounding each of 2000 points of
[1/4, 8) to the nearest number gives a relative error at most u.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

T = 3                                         # binary digits
EPS = F(1, 2 ** (T - 1))
U = EPS / 2
NUMS = sorted({(1 + F(m, 2 ** (T - 1))) * F(2) ** e for e in range(-2, 3) for m in range(2 ** (T - 1))})
NUMS.append(F(8))                             # the first number of the next binade
assert len(NUMS) == 21 and NUMS[0] == F(1, 4)
for x, y in zip(NUMS, NUMS[1:]):
    assert EPS / 2 <= (y - x) / x <= EPS
for i in range(2000):
    x = F(1, 4) + F(i, 2000) * (8 - F(1, 4))
    fx = min(NUMS, key=lambda y: abs(y - x))
    assert abs(fx - x) / x <= U
assert NUMS[NUMS.index(1) + 1] - 1 == EPS

ALT = ("A number line from 0 to 8 with 21 short ticks. Between 1/4 and 1/2 the ticks are very close, between 1 and "
       "2 they are 1/4 apart, between 2 and 4 they are 1/2 apart, and between 4 and 8 they are 1 apart. Braces under "
       "the line mark the gap 1/4 after 1 and the gap 1 after 4.")


@figure("a2-nla-floating-line", size=(FULL, 0.95), aspect="auto", alt=ALT)
def floating_line(c):
    c.segment((0, 0), (8.3, 0), color="muted", width=style.AXIS)
    for x in NUMS:
        c.segment((float(x), -0.12), (float(x), 0.12), color="accent", width=style.VECTOR)
    for x, t in [(0, "0"), (1, "1"), (2, "2"), (4, "4"), (8, "8")]:
        c.label((x, 0.12), t, pos="above", size="footnotesize")
    c.point((0, 0), color="ink", hollow=True, r=1.2)
    c.brace((1.25, -0.2), (1, -0.2), r"\varepsilon = 2^{-2}", size="footnotesize")
    c.brace((5, -0.2), (4, -0.2), r"2^{2}\varepsilon", size="footnotesize")
