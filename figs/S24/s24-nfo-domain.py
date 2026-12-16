"""S24, Chapter 2, fig:nfo-domain (05-nfo-domain-hunt.md).

Three number lines for the domain of ln(4 - x^2)/(x - 1): the logarithm needs -2 < x < 2, the fraction needs x != 1,
and both together give (-2, 1) and (1, 2). Open circles mark the numbers left out.
"""
import math

from mhb.figlib import WIDE, figure

def defined(x):
    return 4 - x * x > 0 and x != 1


assert [defined(x) for x in (-2, -1.9, 0, 1, 1.5, 2)] == [False, True, True, False, True, False]
assert abs(math.log(4) / -1 + 1.386) < 0.001

ALT = ("Three number lines from minus 3 to 3, one above the other. Top, labelled 4 minus x squared greater than 0: "
       "a thick segment from minus 2 to 2 with open circles at both ends. Middle, labelled x not equal to 1: the "
       "whole line thick, with an open circle at 1. Bottom, labelled the domain: thick segments from minus 2 to 1 "
       "and from 1 to 2, with open circles at minus 2, 1 and 2.")


@figure("s24-nfo-domain", size=(WIDE, 1.7), aspect="auto", alt=ALT)
def domain(c):
    rows = [(2.0, [(-2, 2)], [-2, 2], r"4 - x^2 > 0"),
            (1.0, [(-3.2, 3.2)], [1], r"x \neq 1"),
            (0.0, [(-2, 1), (1, 2)], [-2, 1, 2], r"\text{domain}")]
    for y, segs, holes, lab in rows:
        c.number_line(-3, 3, y=y)
        for u, v in segs:
            c.segment((u, y), (v, y), color="accent", width=2.4)
        for h in holes:
            c.point((h, y), hollow=True, r=2.4, color="accent")
        c.label((3.6, y), lab, pos="right", size="footnotesize")
