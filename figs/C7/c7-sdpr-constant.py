"""C7, Chapter 11, fig:sdpr-constant. What the program counts for an edge, and how often the plane separates it.

The program finds the constant by halving, checks 0.87856 < alpha < 0.87858 and the angle 133.56 degrees, and checks that
the dotted line is nowhere below the solid curve."""

import math

from mhb.figlib import WIDE, figure

lo, hi = math.pi / 2, math.pi
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if 1 - math.cos(mid) - mid * math.sin(mid) < 0 else (lo, mid)
STAR = math.degrees(lo)
ALPHA = 2 / (math.pi * math.sin(lo))
assert 0.87856 < ALPHA < 0.87858 and 133.563 < STAR < 133.564


def counts(x):
    return (1 - math.cos(math.radians(x))) / 2


def plane(x):
    return x / 180


def line(x):
    return x / 180 / ALPHA


assert all(line(x / 10) >= counts(x / 10) - 1e-12 for x in range(1801))
assert abs(line(STAR) - counts(STAR)) < 1e-9

ALT = ("A plot over the angle from 0 to 180 degrees with values from 0 to 1.14. The solid curve starts flat at 0, has 0.5 "
       "at 90 degrees and ends flat at 1. The dashed line goes straight from 0 to 1 and meets the curve at 90 degrees. The "
       "dotted line is steeper. It goes from 0 to 1.138 and touches the solid curve from above at 133.56 degrees, where "
       "both have the value 0.845.")
assert f"{line(180):.3f}" == "1.138" and f"{counts(STAR):.3f}" == "0.845"


@figure("c7-sdpr-constant", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def constant(c):
    c.view(-14, 222, -0.12, 1.24)
    c.axes(0, 180, 0, 1, xlabel=r"\theta", ylabel="", xticks=[45, 90, 180], yticks=[0.5, 1],
           xticklabels=[r"45^\circ", r"90^\circ", r"180^\circ"], yticklabels=[r"\frac12", "1"], over=0.0)
    c.function(counts, 0, 180, color="series1", width=1.4)
    c.segment((0, 0), (180, 1), color="series2", width=1.1, dash="dashed")
    c.segment((0, 0), (180, line(180)), color="series3", width=1.1, dash="dotted")
    c.helper((STAR, 0), (STAR, counts(STAR)))
    c.point((STAR, counts(STAR)), color="ink", r=2.2)
    c.label((STAR, 0), r"133.56^\circ", pos="below", gap=4)
    c.text((180, 1.0), "program", pos="below right", color="series1", gap=4)
    c.text((112, plane(112)), "plane", pos="below right", color="series2", gap=4)
    c.label((180, line(180)), r"\theta / (\alpha_{\mathrm{GW}} \pi)", pos="right", color="series3", gap=4)
