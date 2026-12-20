"""F5, Chapter 11, fig:tdeg-opening. The c.e. Turing degrees with the degrees of Friedberg and Muchnik.

0 is at the bottom and 0' at the top. The degrees a and b of the sets A and B of thm:tdeg-friedberg-muchnik lie
between them, with no line between a and b. The program runs FriedbergMuchnik against Opponents and checks that
both sets get members, as in the run of the text.
"""

from f5tdeg import OPPONENTS, friedberg_muchnik

from mhb.figlib import FULL, figure, tint

A, B, *_ = friedberg_muchnik(OPPONENTS, 12)
assert A == [1, 3, 11, 21] and B == [2, 4, 10, 27]

ALT = ("A diamond of four nodes. At the bottom is 0, the degree of the decidable sets; at the top is 0', the "
       "degree of K. On the left and right in the middle are a and b, joined to 0 below and to 0' above, with no "
       "line between them.")

NODES = {"0": (0.0, 0.0), "a": (-1.4, 1.1), "b": (1.4, 1.1), "top": (0.0, 2.2)}
TEX = {"0": r"\mathbf{0}", "a": r"\mathbf{a}", "b": r"\mathbf{b}", "top": r"\mathbf{0}'"}


@figure("f5-tdeg-opening", size=(FULL * 0.6, 1.9), alt=ALT)
def opening(c):
    c.view(-3.4, 3.4, -0.5, 2.7)
    c.polygon([(0, 0), (-1.4, 1.1), (0, 2.2), (1.4, 1.1)], fill=tint("accent", 0.9), color=None)
    for p, q in (("0", "a"), ("0", "b"), ("a", "top"), ("b", "top")):
        c.segment(NODES[p], NODES[q], color="muted", width=0.5)
    for k, (x, y) in NODES.items():
        c.point((x, y), color="accent" if k in "ab" else "ink", r=2.2)
    c.label(NODES["0"], TEX["0"], pos="below")
    c.label(NODES["top"], TEX["top"], pos="above")
    c.label(NODES["a"], TEX["a"], pos="left")
    c.label(NODES["b"], TEX["b"], pos="right")
    c.label((0.25, 0.0), r"\text{decidable}", pos="right", size="scriptsize", color="muted")
    c.label((0.25, 2.2), r"\deg(K)", pos="right", size="scriptsize", color="muted")
    c.label((0.0, 1.1), r"\text{incomparable}", pos="center", size="scriptsize", color="muted")
