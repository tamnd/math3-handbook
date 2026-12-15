"""S18, Chapter 3, fig:rexp-nested (02-rexp-squeeze.md).

(a) The exponent intervals [1.4, 1.5], [1.41, 1.42], [1.414, 1.415] around sqrt 2, one under the other. (b) The power
intervals [2^1.4, 2^1.5], [2^1.41, 2^1.42], [2^1.414, 2^1.415], each inside the one above it.
"""
import math

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
EXP = [(1.4, 1.5), (1.41, 1.42), (1.414, 1.415)]
POW = [(2 ** a, 2 ** b) for a, b in EXP]
for (a, b), (c, d) in zip(EXP, EXP[1:]):
    assert a <= c < d <= b
for (a, b), (c, d) in zip(POW, POW[1:]):
    assert a <= c < d <= b
assert all(a < R2 < b for a, b in EXP) and all(a < 2 ** R2 < b for a, b in POW)
assert abs(POW[0][0] - 2.639016) < 1e-6 and abs(POW[2][1] - 2.666597) < 1e-6
ROWS = [3, 2, 1]


def bar(c, a, b, y, col):
    c.segment((a, y), (b, y), color=col, width=1.6)
    c.tick((a, y), (0, 1), length=6, color=col)
    c.tick((b, y), (0, 1), length=6, color=col)


@figure("s18-rexp-nested", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt="Left: three intervals of exponents one under the other, from 1.4 to 1.5, from 1.41 to 1.42 and from 1.414 to 1.415, each inside the one above, with a dashed line at the square root of 2 through all of them. Right: the matching intervals of powers of 2, from about 2.639 to 2.828, from 2.657 to 2.676, and from 2.6648 to 2.6666, also nested, with a dashed line at 2 to the root 2.")
def nested(a, b):
    ne = [f"[{x0:g},\\ {x1:g}]" for x0, x1 in EXP]
    npw = [f"[2^{{{x0:g}}},\\ 2^{{{x1:g}}}]" for x0, x1 in EXP]
    for c, ivs, mid, lab, lo, hi, step, names in ((a, EXP, R2, r"\sqrt{2}", 1.4, 1.5, 0.05, ne),
                                                (b, POW, 2 ** R2, r"2^{\sqrt{2}}", 2.6, 2.9, 0.1, npw)):
        c.number_line(lo, hi, step=step, y=0, over=step / 3)
        c.segment((mid, 0.4), (mid, 3.5), color="muted", dash="dashed")
        c.label((mid, 3.5), lab, pos="above", color="muted")
        for (x0, x1), y, col, t in zip(ivs, ROWS, ("ink", "ink", "accent"), names):
            bar(c, x0, x1, y, col)
            c.label((x1, y), t, pos="right", color=col, size="footnotesize", gap=4)
    a.caption = "exponents"
    b.caption = "powers of 2"
