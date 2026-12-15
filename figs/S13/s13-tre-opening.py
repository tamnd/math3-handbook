"""S13, Chapter 9, fig:tre-opening. A coin and a spinner with three equal parts: the same six outcomes in a table
and in a tree."""

from mhb.figlib import FULL, figure
from _s13 import table, tree

COIN = [r"\mathrm{H}", r"\mathrm{T}"]
SPIN = [r"\mathrm{R}", r"\mathrm{B}", r"\mathrm{G}"]
name = lambda s: s[len(r"\mathrm{"):-1]


@figure("s13-tre-opening", size=(FULL, 1.75), alt="(a) A table with the coin, H and T, down the left and the spinner, R, B and G, across the top. Its six cells are HR, HB, HG, TR, TB and TG. (b) A tree with two branches H and T, and from each of them three branches R, B and G, ending in the same six outcomes.")
def opening(c):
    rows = [[""] + SPIN] + [[a] + [r"\mathrm{" + name(a) + name(b) + "}" for b in SPIN] for a in COIN]
    table(c, rows, at=(0.2, 1.0), cw=0.55, rh=0.4, top=True)
    assert sum(len(r) - 1 for r in rows[1:]) == 6
    c.text((1.1, -0.45), "(a) a table", pos="center", size="footnotesize")
    out = tree(c, [COIN, SPIN], at=(3.0, 0.45), dx=0.85, dy=0.27, size="footnotesize",
               leaf=lambda p: r"\mathrm{" + "".join(name(x) for x in p) + "}")
    assert len(out) == 6
    c.text((4.0, -0.45), "(b) a tree", pos="center", size="footnotesize")
