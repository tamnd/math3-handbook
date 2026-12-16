"""Helpers for the figures of S22, Chapter 1: bars with a frame, and the rates of the polio trial of 1954.

The counts of the trial are those of Table 1 of Meier (1972), adapted from the report of Francis (1955). A rate is
the number of polio cases for each 100,000 children, rounded to a whole number.
"""
from mhb.figlib import tint

# (children, polio cases) in the areas with a placebo, and in the areas with observed controls.
SALK_RANDOM = {"vaccine": (200_745, 57), "placebo": (201_229, 142), "no consent": (338_778, 157)}
SALK_OBSERVED = {"vaccine": (221_998, 56), "grades 1, 3": (725_173, 391), "no consent": (123_605, 54)}


def rate(group):
    """The rate per 100,000 of a group (children, cases), rounded to a whole number."""
    n, cases = group
    return round(cases * 100_000 / n)


def bar(c, x0, x1, h, k=0.8, color="accent"):
    """A bar from x0 to x1 on the base line, of the height h, with a light fill and an ink edge."""
    c.polygon([(x0, 0), (x1, 0), (x1, h), (x0, h)], fill=tint(color, k), color="ink", width=0.6)
