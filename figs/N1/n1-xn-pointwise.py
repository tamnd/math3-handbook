"""N1, Chapter 14, fig:fs-xn-pointwise. The powers x^n on [0, 1] tend to a limit with a jump.

The graphs of x^n for n = 1, 2, 4, 8 and 32 on [0, 1], each labelled with its n where it crosses the height 0.3. At each x < 1 the values tend to 0, and at x = 1 they are all
1, so the limit is 0 on [0, 1) and 1 at 1: the thick grey line on the axis, a hollow dot at (1, 0) and a full dot at
(1, 1). The program checks the first n with x^n < 0.1: n = 4 at x = 0.5, n = 22 at x = 0.9 and n = 230 at x = 0.99.
"""

from mhb.figlib import WIDE, figure, style

NS = (1, 2, 4, 8, 32)


def first_below(x, eps=0.1):
    n = 1
    while x ** n >= eps:
        n += 1
    return n


assert first_below(0.5) == 4 and first_below(0.9) == 22 and first_below(0.99) == 230
assert all(0.999 ** n > 0.9 for n in NS)        # near 1 every curve is still high


@figure("n1-xn-pointwise", size=(WIDE, 2.4), aspect="auto", alt="The graphs of x to the powers 1, 2, 4, 8 and 32 on the interval from 0 to 1. All of them start at 0 and end at the point (1, 1); the larger the power, the longer the graph stays near the axis before it rises. A thick grey line on the axis from 0 to 1 ends in a hollow dot, and a full dot sits at (1, 1).")
def xn(c):
    c.axes(0, 1.12, 0, 1.12, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1], xticklabels=[r"\tfrac12", "1"])
    c.segment((0, 0), (1, 0), color="muted", width=2.4)
    for i, n in enumerate(NS):
        c.function(lambda x, n=n: x ** n, 0, 1, n=300, color="accent", dash=style.SERIES_DASH[i % 5])
    for n in NS:
        x = 0.3 ** (1 / n)
        c.label((x, 0.3), f"{n}", pos="below right", size="footnotesize")
    c.point((1, 0), hollow=True, color="muted")
    c.point((1, 1))
