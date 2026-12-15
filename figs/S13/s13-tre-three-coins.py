"""S13, Chapter 9, fig:tre-three-coins. The tree of three coins: 2 times 2 times 2 = 8 paths, with the number of
heads at each leaf."""

from mhb.figlib import FULL, figure
from _s13 import tree

S = [r"\mathrm{H}", r"\mathrm{T}"]


@figure("s13-tre-three-coins", size=(FULL, 2.3), alt="A tree for three coins with three stages of branches H and T. The eight leaves are HHH with 3 heads, HHT, HTH and THH with 2 heads, HTT, THT and TTH with 1 head, and TTT with 0 heads.")
def three_coins(c):
    word = lambda p: "".join(x[-2] for x in p)
    out = tree(c, [S, S, S], at=(0.8, 0.0), dx=0.9, dy=0.26, size="footnotesize",
               leaf=lambda p: r"\mathrm{" + word(p) + r"}\quad " + str(word(p).count("H")))
    heads = [word(p).count("H") for p, _ in out]
    assert len(out) == 8 and [heads.count(k) for k in range(4)] == [1, 3, 3, 1]
    c.text((4.6, 1.15), "heads", pos="center", size="footnotesize")
