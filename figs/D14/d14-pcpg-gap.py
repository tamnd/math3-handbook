"""D14, Chapter 11, fig:pcpg-gap. A reduction sends the members of A to val = 1 and all other words to val <= 1 - eps.

The figure uses eps = 0.3 and seven words outside A.
"""

from mhb.figlib import FULL, figure, tint

EPS = 0.3
INSIDE = [11.4, 12.1, 12.8]
OUTSIDE = [(1.2, 0.18), (2.2, 0.31), (3.2, 0.42), (4.2, 0.55), (5.2, 0.61), (6.2, 0.66), (7.2, 0.70)]
assert all(v <= 1 - EPS + 1e-12 for _, v in OUTSIDE) and max(v for _, v in OUTSIDE) == 1 - EPS

ALT = ("At the top is a long rectangle that stands for all words. A vertical line divides it into a left part, words outside A, with seven points, and a coloured right part, words of A, with three points. "
       "Below is a line for the value val from 0 to 1, with a mark at 1 minus epsilon. Thin arrows go from the seven points on the left to values of at most 1 minus epsilon, and one of them ends at this mark. "
       "Heavy coloured arrows go from the three points on the right to the value 1. "
       "The part of the line between 1 minus epsilon and 1 is a grey band with the word empty, and no arrow ends in it.")

X0, X1 = 0.6, 12.6


def at(v):
    return X0 + (X1 - X0) * v


@figure("d14-pcpg-gap", size=(FULL, 1.75), alt=ALT)
def draw(c):
    c.polygon([(9.2, 3.0), (13.2, 3.0), (13.2, 3.9), (9.2, 3.9)], color=None, fill=tint("accent", 0.85))
    c.polygon([(0.2, 3.0), (13.2, 3.0), (13.2, 3.9), (0.2, 3.9)], width=0.8)
    c.segment((9.2, 3.0), (9.2, 3.9), width=0.8)
    c.label((4.7, 4.2), r"\text{words outside } A", pos="center", size="small")
    c.label((11.2, 4.2), r"\text{words of } A", pos="center", size="small")
    c.polygon([(at(1 - EPS) + 0.05, 0.0), (at(1) - 0.05, 0.0), (at(1) - 0.05, 0.4), (at(1 - EPS) + 0.05, 0.4)], color=None, fill="light")
    c.text(((at(1 - EPS) + at(1)) / 2, 0.2), "empty", size="footnotesize")
    c.segment((at(0), 0), (at(1), 0), width=1.0)
    for v, name in ((0, "0"), (1 - EPS, r"1 - \varepsilon"), (1, "1")):
        c.segment((at(v), -0.1), (at(v), 0.1), width=1.0)
        c.label((at(v), -0.12), name, pos="below", size="small")
    c.label((at(0) - 0.12, 0), r"\mathrm{val}", pos="left", size="small")
    for x, v in OUTSIDE:
        c.arrow((x, 3.32), (at(v), 0.08), width=0.7)
        c.point((x, 3.4), r=1.9)
    for i, x in enumerate(INSIDE):
        c.arrow((x, 3.32), (at(1), 0.08), width=1.5, color="accent")
        c.point((x, 3.4), r=2.2, color="accent")
    c.view(-0.4, 13.3, -0.6, 4.45)
