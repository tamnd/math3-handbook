"""A14, Chapter 4, fig:prd-spectral. Left: the Priestley space {x, y, z}, discrete, with x < y and x < z, and the
closure {x, y} of {y} in the spectral topology outlined. Right: its five up-sets ordered by inclusion, the open sets
of the spectral topology. Checked by the asserts: the up-sets are computed from the order, there are five, the
lines are the covers of inclusion, and the closure of {y} is the down-set of y."""

import itertools

from mhb.figlib import figure

PTS = "xyz"
LE = {(a, a) for a in PTS} | {("x", "y"), ("x", "z")}
UP = [set(s) for k in range(4) for s in itertools.combinations(PTS, k)
      if all(b in s for a in s for b in PTS if (a, b) in LE)]
assert len(UP) == 5
assert {a for a in PTS if (a, "y") in LE} == {"x", "y"}


def name(s):
    return r"\varnothing" if not s else (r"X" if len(s) == 3 else r"\{" + ", ".join(sorted(s)) + r"\}")


AT = {r"\varnothing": (0, 0), r"\{y\}": (-0.7, 0.7), r"\{z\}": (0.7, 0.7), r"\{y, z\}": (0, 1.4), "X": (0, 2.1)}
assert sorted(AT) == sorted(name(s) for s in UP)
COV = [(name(a), name(b)) for a in UP for b in UP if a < b and len(b) == len(a) + 1]
assert len(COV) == 5

ALT = ("Left: a point x at the bottom joined by lines to points y and z above it; an outline in color holds x and y "
       "and is labelled closure of y. Right: the sets empty, {y}, {z}, {y, z} and X ordered by inclusion in a "
       "diagram from the bottom to the top.")


@figure("a14-prd-spectral", size=(4.2, 1.9), panels=2, cols=2, alt=ALT)
def spectral(c1, c2):
    at = {"x": (0, 0), "y": (-0.6, 0.8), "z": (0.6, 0.8)}
    c1.rounded_rect(-0.95, -0.3, 0.3, 1.1, 0.2, color="accent", width=0.5)
    c1.label((-0.95, 1.1), r"\overline{\{y\}}", pos="left", size="scriptsize", color="accent")
    for a in "yz":
        c1.segment(at["x"], at[a], color="ink", width=0.6)
    for n, p in at.items():
        c1.point(p, n, pos="right" if n != "y" else "above", r=1.8, size="scriptsize")
    for a, b in COV:
        c2.segment(AT[a], AT[b], color="ink", width=0.5)
    for n, p in AT.items():
        c2.label(p, n, pos="center", size="scriptsize", halo=True)
