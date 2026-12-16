"""F3, Chapter 1, fig:zfc-russell. The two cases of Russell's paradox, R in R and R not in R, each forcing the other.

The program checks the two cases by brute force: for a set r and the rule "x is in R exactly when x is not in x", the
truth value of "r is in r" that the rule asks for is always the opposite of the one assumed.
"""

from mhb.figlib import FULL, figure, tint

for assumed in (True, False):
    required = not assumed          # R is in R exactly when R is not in R
    assert required != assumed

ALT = ("Two panels. Each has a disc, the collection R of sets that are not members of themselves. In the left panel a "
       "dot for R sits inside the disc; it fails the test x not in x, and an arrow carries it out of the disc. In "
       "the right panel the dot sits outside; it passes the test, and an arrow carries it into the disc.")


def disc(c):
    c.circle((0, 0), 1.3, color="accent", width=0.8, fill=tint("accent", 0.88))
    c.label((0, 1.3), r"R = \{x : x \notin x\}", pos="above", color="accent")


@figure("f3-zfc-russell", size=(FULL * 0.85, 1.9), panels=2, alt=ALT)
def russell(a, b):
    for c in (a, b):
        disc(c)
    a.point((-0.4, 0), r"R \in R", pos="below")
    a.path([(-0.3, 0.1), (0.9, 0.6), (2.1, 0.2)], smooth=True, arrow="->", width=0.6)
    a.point((2.2, 0.1), r"R \notin R", pos="below", hollow=True)
    a.text((1.35, 1.0), "fails the test", pos="right", size="footnotesize")
    a.caption = r"assume $R \in R$"
    b.point((2.2, 0.1), r"R \notin R", pos="below")
    b.path([(2.1, 0.2), (0.9, 0.6), (-0.3, 0.1)], smooth=True, arrow="->", width=0.6)
    b.point((-0.4, 0), r"R \in R", pos="below", hollow=True)
    b.text((1.35, 1.0), "passes the test", pos="right", size="footnotesize")
    b.caption = r"assume $R \notin R$"
