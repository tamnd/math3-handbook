"""S22, Chapter 11, fig:mis-regression.

An invented model of two tests. Each person has a skill s from 1 to 5 and a luck l1, l2 from -2 to 2 on each test;
the 125 triples (s, l1, l2) are equally likely, and the scores are s + l1 and s + l2. For each first score t from -1
to 7, the point shows the mean second score of the people with that first score; it is (t + 3)/2, halfway from t to
the overall mean 3. The dashed line is "second score = first score".
"""
from fractions import Fraction as F
from itertools import product

from mhb.figlib import WIDE, figure

G = {}
for s, l1, l2 in product(range(1, 6), range(-2, 3), range(-2, 3)):
    G.setdefault(s + l1, []).append(s + l2)
MEAN2 = {t: F(sum(v), len(v)) for t, v in G.items()}
assert sorted(G) == list(range(-1, 8)) and all(MEAN2[t] == F(t + 3, 2) for t in G)
assert sum(len(v) for v in G.values()) == 125


@figure("s22-mis-regression", size=(WIDE, 2.6), aspect="auto", alt="Points of mean second score against first score, from first score -1 to 7. The points lie on a line from 1 to 5, flatter than the dashed diagonal line where the second score equals the first. They meet the diagonal at 3, the overall mean.")
def regression(c):
    c.axes(-1.6, 7.8, -1.6, 7.8, xlabel="", ylabel="", xticks=[-1, 1, 3, 5, 7], yticks=[-1, 1, 3, 5, 7],
           zero="")
    c.segment((-1.5, -1.5), (7.5, 7.5), color="muted", dash="dashed", width=0.7)
    c.function(lambda t: (t + 3) / 2, -1, 7, color="accent", n=20)
    for t, m in MEAN2.items():
        c.point((t, float(m)), color="accent")
    c.text((7.8, -1.6), "first score", pos="above left", size="footnotesize")
    c.text((0.15, 7.75), "mean second score", pos="right", size="footnotesize")   # right of the y-axis tip
    c.text((6.1, 6.1), "same score", pos="above left", size="footnotesize")
