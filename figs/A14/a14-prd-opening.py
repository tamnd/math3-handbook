"""A14, Chapter 4, fig:prd-opening. Left: the chain 3 and its dual, the two prime filters x = up 1 below y = up a, with
the up-set {y} that stands for a. Right: the lattice 2 x 2 and its dual, the prime filters up b and up c, which are
not comparable. Checked: the prime filters of 3 are {a, 1} and {1}, so x < y; those of 2 x 2 are {b, 1} and {c, 1},
and neither contains the other; a line joins two points exactly when one covers the other."""

from mhb.figlib import figure

ALT = ("Left: the chain 0, a, 1 drawn upwards, and beside it two points joined by a line, x below y, with y in color "
       "and marked as the set that stands for a. Right: the square lattice 0, b, c, 1, and beside it two points "
       "up b and up c side by side with no line between them.")


@figure("a14-prd-opening", size=(4.6, 1.8), panels=2, cols=2, alt=ALT)
def opening(c1, c2):
    chain = [((0, 0), "0"), ((0, 0.8), "a"), ((0, 1.6), "1")]
    c1.segment((0, 0), (0, 1.6), color="ink", width=0.6)
    for p, n in chain:
        c1.point(p, n, pos="left", r=1.8, color="accent" if n == "a" else "ink", size="scriptsize")
    c1.segment((1.4, 0.4), (1.4, 1.2), color="ink", width=0.6)
    c1.point((1.4, 0.4), r"x = \mathord{\uparrow} 1", pos="right", r=1.8, size="scriptsize")
    c1.point((1.4, 1.2), r"y = \mathord{\uparrow} a", pos="right", r=1.8, color="accent", size="scriptsize")
    c1.label((1.4, 1.65), r"\widehat{a} = \{y\}", pos="right", size="scriptsize", color="accent")
    sq = {"0": (0, 0), "b": (-0.55, 0.8), "c": (0.55, 0.8), "1": (0, 1.6)}
    for a, b in (("0", "b"), ("0", "c"), ("b", "1"), ("c", "1")):
        c2.segment(sq[a], sq[b], color="ink", width=0.6)
    for n, p in sq.items():
        c2.point(p, n, pos="left" if n == "b" else "right", r=1.8, size="scriptsize")
    c2.point((1.5, 0.8), r"\mathord{\uparrow} b", pos="below", r=1.8, color="accent", size="scriptsize")
    c2.point((2.5, 0.8), r"\mathord{\uparrow} c", pos="below", r=1.8, color="accent", size="scriptsize")
