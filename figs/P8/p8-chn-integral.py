"""P8, Chapter 10, fig:chn-integral. The entropy integral of Brownian motion and its dyadic sum.

For the distance sqrt(|s - t|) on [0, 1] the covering number is N(e) = floor(1/(2 e^2)) + 1. The figure shows
sqrt(log N(e)) as steps, and in panel (b) the rectangles over (2^(-k-1), 2^(-k)] with the height sqrt(log N(2^(-k))).
The program checks that the integral is 0.966 and that the sum is twice the area of the rectangles.
"""

import math

from mhb.figlib import FULL, figure


def number(e):
    return math.floor(1 / (2 * e * e)) + 1


FIRST, LAST = 0.0325, 0.8
BREAKS = [1 / math.sqrt(2 * j) for j in range(1, 600) if 1 / math.sqrt(2 * j) > FIRST]
assert all(number(0.999 * e) == j + 1 and number(1.001 * e) == j for j, e in enumerate(BREAKS, 1))
STEPS = [(LAST, 0.0)]
for j, e in enumerate(BREAKS, 1):
    STEPS += [(e, math.sqrt(math.log(j))), (e, math.sqrt(math.log(j + 1)))]
STEPS.append((FIRST, STEPS[-1][1]))
AREA = STEPS + [(FIRST, 0.0)]

BOXES = [(2.0**-(k + 1), 2.0**-k, math.sqrt(math.log(number(2.0**-k)))) for k in range(1, 5)]
for lo, hi, h in BOXES:
    assert all(h <= math.sqrt(math.log(number(lo + (hi - lo) * i / 50))) for i in range(1, 51))
total = sum(2.0**-k * math.sqrt(math.log(number(2.0**-k))) for k in range(1, 40))
rectangles = sum(2.0**-(k + 1) * math.sqrt(math.log(number(2.0**-k))) for k in range(1, 40))
assert math.isclose(total, 2 * rectangles)
CUT = 200_000
integral = sum((1 / math.sqrt(2 * j) - 1 / math.sqrt(2 * j + 2)) * math.sqrt(math.log(j + 1)) for j in range(1, CUT))
integral += math.sqrt(math.log(CUT) / (2 * CUT))
assert rectangles < integral
assert math.isclose(integral, 0.966, abs_tol=5e-4)

ALT = ("Two copies of a decreasing step function that is 0 for epsilon above 0.71 and grows without bound at 0. "
       "(a) The area below it is shaded. (b) Grey rectangles over intervals that are halved again and again lie below "
       "the steps.")


@figure("p8-chn-integral", size=(FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def integral_and_sum(a, b):
    a.region(AREA, color="accent")
    for lo, hi, h in BOXES:
        b.polygon([(lo, 0), (hi, 0), (hi, h), (lo, h)], fill="light", color="muted", width=0.6)
    for c in (a, b):
        c.axes(0, LAST, 0, 2.6, xlabel="\\varepsilon", ylabel="", xticks=[0.25, 0.5],
               xticklabels=["\\frac14", "\\frac12"], yticks=[1, 2], over=0.05)
        c.curve(STEPS, color="accent", width=1.1)
    a.label((0.33, 1.3), "\\sqrt{\\log N(\\varepsilon)}", pos="above right", size="footnotesize")
    a.caption = "the entropy integral"
    b.caption = "half of the sum"
