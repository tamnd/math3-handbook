"""S9, Chapter 9, fig:prp-four. One relationship, a cyclist at 15 km each hour, in four views: words, a table, an
equation and a graph. The constant 15 is in all four."""

from mhb.figlib import FULL, figure, tint
from _s9 import ratio_table
from s9kit_prp import graph_at

PAIRS = [(1, 15), (2, 30), (3, 45), (4, 60)]


def tag(c, p, words):
    c.text(p, words, pos="right", size="small", color="accent")


@figure("s9-prp-four", size=(FULL, 2.6), alt="Four views of a cyclist at 15 km each hour: the words, a table of hours 1 to 4 over km 15 to 60, the equation d equals 15 times t, and a graph with a line from the origin through (1, 15).")
def four(c):
    tag(c, (0, 5.0), "words")
    c.text((0, 4.5), "15 km for each hour", pos="right", size="normalsize")
    tag(c, (0, 3.6), "table")
    ratio_table(c, ["hours", "km"], PAIRS, cell=(0.8, 0.6), name_w=1.2, at=(0, 2.2))
    tag(c, (0, 1.4), "equation")
    c.polygon([(0, 0.35), (3.6, 0.35), (3.6, 1.0), (0, 1.0)], color="ink", width=0.6, fill=tint("accent", 0.85))
    c.label((1.8, 0.68), r"d = 15 \times t", pos="center", size="normalsize")
    tag(c, (5.6, 5.0), "graph")
    P = graph_at(c, (7.8, 0.4), 4, 60, 1, 15, 1.2, 0.065, xname="time (h)", yname="distance (km)")
    c.curve([P(0, 0), P(4, 60)], color="accent", width=1.0)
    for x, y in PAIRS:
        c.point(P(x, y), color="accent", r=2.2)
    c.path([P(1, 0), P(1, 15)], color="accent", width=0.5, dash="dashed")
    c.label(P(1, 15), "(1,\\,15)", pos="above left", size="footnotesize")
