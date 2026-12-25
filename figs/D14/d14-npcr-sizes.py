"""D14, Chapter 2, fig:npcr-sizes. T^2 and T log T for T from 10^2 to 10^8, on logarithmic axes."""

import math

from mhb.figlib import FULL, figure

LO, HI, AT = 2, 8, 6


def square(e):
    """The logarithm to the base 10 of T^2, for T = 10^e."""
    return 2 * e


def tlog(e):
    """The logarithm to the base 10 of T log T with the binary logarithm, for T = 10^e."""
    return e + math.log10(e * math.log2(10))


assert square(AT) == 12
assert math.isclose(10 ** tlog(AT), 1.99e7, rel_tol=0.01)
assert math.isclose(10 ** (square(AT) - tlog(AT)), 50_000, rel_tol=0.01)

ALT = ("Two curves over T from 10 to the power 2 to 10 to the power 8, with powers of ten on both axes. The upper, "
       "solid line is T squared and goes from 10 to the 4 to 10 to the 16. The lower, dashed curve is T log T and ends "
       "a little above 10 to the 9. A vertical dotted line at T equal to 10 to the 6 joins the dots at 10 to the 12 "
       "and at about 2 times 10 to the 7.")


@figure("d14-npcr-sizes", size=(FULL, 2.6), aspect="auto", alt=ALT)
def sizes(c):
    xs, ys = list(range(LO, HI + 1)), list(range(4, 17, 4))
    c.axes(LO, HI, 0, 16, xlabel="T", ylabel="", xticks=xs, yticks=[0, *ys], xticklabels=[f"10^{{{x}}}" for x in xs],
           yticklabels=["1", *(f"10^{{{y}}}" for y in ys)], origin=(LO, 0), zero="", grid=True, over=0.25)
    c.segment((AT, 0), (AT, square(AT)), color="muted", width=0.8, dash="dotted")
    c.curve([(LO, square(LO)), (HI, square(HI))], color="accent")
    c.curve([(LO + k * (HI - LO) / 60, tlog(LO + k * (HI - LO) / 60)) for k in range(61)], color="ink", dash="dashed")
    c.point((AT, square(AT)), r"10^{12}", pos="above left", color="accent")
    c.point((AT, tlog(AT)), r"\approx 2 \cdot 10^7", pos="below right")
    c.label((7.3, square(7.3)), "T^2", pos="above left", color="accent")
    c.label((7.5, tlog(7.5)), r"T \log T", pos="above")
