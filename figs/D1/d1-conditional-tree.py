"""D1, Chapter 15, fig:conditional-tree. A probability tree for two draws without replacement from an urn with 3 red
and 2 blue balls.

The root splits by the first ball, each child by the second ball given the first. The method: the program computes
the conditional probabilities from the counts left in the urn, multiplies along each path, checks that the four
leaves add up to 1, that the two leaves with a red second ball add up to 3/5, and that the counts agree with a list of
all 20 ordered pairs of different balls.
"""

from fractions import Fraction as F
from itertools import permutations

from mhb.figlib import WIDE, figure, style, tint

BALLS = ["R", "R", "R", "B", "B"]
PAIRS = list(permutations(range(5), 2))
assert len(PAIRS) == 20

FIRST = {"R": F(3, 5), "B": F(2, 5)}
SECOND = {("R", "R"): F(2, 4), ("R", "B"): F(2, 4), ("B", "R"): F(3, 4), ("B", "B"): F(1, 4)}
LEAF = {k: FIRST[k[0]] * v for k, v in SECOND.items()}
assert sum(LEAF.values()) == 1
assert LEAF[("R", "R")] + LEAF[("B", "R")] == F(3, 5)
for k, v in LEAF.items():
    assert v == F(sum(1 for i, j in PAIRS if (BALLS[i], BALLS[j]) == k), 20)

NAME = {"R": "red", "B": "blue"}
ROOT = (0.0, 0.0)
MID = {"R": (2.0, 0.85), "B": (2.0, -0.85)}
END = {("R", "R"): (4.0, 1.3), ("R", "B"): (4.0, 0.4), ("B", "R"): (4.0, -0.4), ("B", "B"): (4.0, -1.3)}

ALT = ("A tree that grows to the right. From the root, an edge with 3/5 goes to 'red' and an edge with 2/5 to "
       "'blue'. From red, two edges with 1/2 go to red and blue; from blue, an edge with 3/4 goes to red and one "
       "with 1/4 to blue. The leaves carry the products 6/20, 6/20, 6/20 and 2/20; the two leaves with a red second "
       "ball are marked.")


def frac(x):
    return rf"\tfrac{{{x.numerator}}}{{{x.denominator}}}"


@figure("d1-conditional-tree", size=(WIDE, 2.1), alt=ALT)
def tree(c):
    c.point(ROOT, r=1.8)
    c.text((ROOT[0] - 0.1, ROOT[1]), "start", pos="left", size="footnotesize")
    for a, m in MID.items():
        c.segment(ROOT, m, width=style.VECTOR)
        c.label(((ROOT[0] + m[0]) / 2, (ROOT[1] + m[1]) / 2), frac(FIRST[a]), pos="above" if a == "R" else "below",
                size="footnotesize")
        c.point(m, r=1.8)
        c.text((m[0], m[1]), NAME[a], pos="above" if a == "R" else "below", size="footnotesize", gap=4)
    for (a, b), e in END.items():
        m = MID[a]
        red2 = b == "R"
        c.segment(m, e, width=style.CURVE if red2 else style.VECTOR, color="accent" if red2 else "ink")
        c.label(((m[0] + e[0]) / 2, (m[1] + e[1]) / 2), frac(SECOND[(a, b)]),
                pos="above" if e[1] > m[1] else "below", size="footnotesize")
        c.point(e, r=1.8, color="accent" if red2 else "ink")
        c.text((e[0] + 0.12, e[1]), f"{NAME[a]}, {NAME[b]}", pos="right", size="footnotesize")
        v = LEAF[(a, b)]
        c.label((e[0] + 1.55, e[1]), rf"\tfrac{{{v * 20}}}{{20}}", pos="right", size="footnotesize",
                color="accent" if red2 else "ink")
    c.text((2.0, 1.75), "first ball", pos="center", size="footnotesize", color="muted")
    c.text((4.0, 1.75), "second ball", pos="center", size="footnotesize", color="muted")
