"""D3, Chapter 2, fig:gmat-opening. A graph with twelve vertices and no perfect matching.

The set S = {s, t} leaves four odd components: the triangles abc, def and hij and the single vertex g. The method:
the program counts odd(G - S) = 4 > 2 = |S|, and checks by trying all matchings that the largest one has 5 edges,
so that (12 + 2 - 4)/2 = 5, as the Tutte-Berge formula says.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, components, deficiency, edge, nu, odd_count  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

COMPS = [["a", "b", "c"], ["d", "e", "f"], ["g"], ["h", "i", "j"]]
INSIDE = [("a", "b"), ("b", "c"), ("a", "c"), ("d", "e"), ("e", "f"), ("d", "f"), ("h", "i"), ("i", "j"),
          ("h", "j")]
TO_S = [("s", "a"), ("s", "b"), ("s", "d"), ("s", "g"), ("t", "g"), ("t", "f"), ("t", "h"), ("t", "i"), ("s", "t")]
ADJ = adjacency(list("stabcdefghij"), INSIDE + TO_S)
assert sorted(map(sorted, components(ADJ, ["s", "t"]))) == sorted(COMPS)
assert odd_count(ADJ, ["s", "t"]) == 4 and nu(ADJ) == 5 and deficiency(ADJ) == 2

POS = {"s": (-0.55, 1.25), "t": (0.55, 1.25), "a": (-2.35, 0.25), "b": (-1.85, -0.35), "c": (-2.6, -0.45),
       "d": (-1.05, 0.25), "e": (-1.3, -0.45), "f": (-0.55, -0.35), "g": (0.15, 0.1), "h": (1.15, 0.25),
       "i": (1.85, 0.2), "j": (1.5, -0.45)}
LPOS = {"s": "above", "t": "above", "a": "left", "b": "below", "c": "below", "d": "left", "e": "below",
        "f": "below", "g": "below", "h": "left", "i": "right", "j": "below"}
COLOR = {v: f"series{i + 1}" for i, cpt in enumerate(COMPS) for v in cpt}

ALT = ("Two dots s and t at the top, joined by a line. Below them four groups in four colors: a triangle a, b, c; "
       "a triangle d, e, f; a single dot g; and a triangle h, i, j. Lines join s to a, b, d and g, and t to f, g, "
       "h and i.")


@figure("d3-gmat-opening", size=(WIDE * 0.8, 1.9), alt=ALT)
def opening(c):
    for u, v in TO_S:
        edge(c, POS[u], POS[v], color="muted")
    for u, v in INSIDE:
        edge(c, POS[u], POS[v], color=COLOR[u], width=style.CURVE)
    for v, p in POS.items():
        c.point(p, v, pos=LPOS[v], color=COLOR.get(v, "ink"), hollow=v in "st", r=3.0 if v in "st" else 2.2)
