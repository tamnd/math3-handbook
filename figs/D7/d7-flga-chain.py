"""D7, Chapter 10, fig:flga-chain. A flag G with one root r, a random set T of four nonroots, and S inside T."""

from math import hypot

from mhb.figlib import figure

from flagkit import graph

POS = {"r": (0.0, 0.0), "a": (-0.75, 0.55), "b": (0.7, 0.75), "c": (0.85, -0.45), "d": (-0.55, -0.8),
       "e": (-2.1, 1.0), "f": (-2.3, -0.5), "g": (-1.2, 2.05), "h": (0.9, 2.2), "i": (2.2, 1.2), "j": (2.5, -0.4),
       "k": (1.5, -1.9), "l": (-0.3, -2.3), "m": (-1.7, -1.7)}
EDGES = [("r", "a"), ("r", "b"), ("a", "b"), ("r", "d"), ("c", "d"), ("a", "e"), ("e", "f"), ("a", "g"), ("g", "h"),
         ("b", "h"), ("b", "i"), ("i", "j"), ("c", "j"), ("c", "k"), ("k", "l"), ("d", "l"), ("d", "m"), ("f", "m"),
         ("r", "i"), ("e", "g")]
T, S, INNER, OUTER = "abcd", "ab", 1.3, 3.0
assert all((hypot(*p) < INNER - 0.2) == (v in T or v == "r") for v, p in POS.items())
assert all(hypot(*p) < OUTER - 0.2 for p in POS.values())
ALT = ("A large circle G with fourteen vertices and some edges. A smaller dashed circle in the middle contains the root r, "
       "drawn as a square, and four other vertices. The smaller circle has the label T. Two of these four are filled and labeled S.")


@figure("d7-flga-chain", size=(4.2, 2.6), aspect="equal", alt=ALT)
def chain(c):
    c.circle((0, 0), OUTER, fill="white", color="ink", width=0.9)
    c.circle((0, 0), INNER, fill="accent!12", color="accent", width=0.9, dash="dashed")
    graph(c, (0, 0), POS, EDGES, roots=("r",), marked=S, r=0.12, width=0.7)
    c.label((0.0, -0.36), "r", pos="center", size="footnotesize")
    c.label((3.0, 2.0), "G", pos="center")
    c.label((1.52, -1.0), "T", pos="center", color="accent")
    c.label((0.0, 0.92), "S", pos="center", color="accent", size="footnotesize")
