"""D3, Chapter 2, fig:gmat-barrier. A barrier S = {s1, s2, s3}.

G - S has the odd components u1, u2, u3, abc and def and the even component gh. The method: the program tries every
set of vertices and checks that the largest value of odd(G - S) - |S| is 2, that S attains it, and that the largest
matching has (14 - 2)/2 = 6 edges.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, deficiency, edge, nu, odd_count  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

S = ["s_1", "s_2", "s_3"]
INSIDE = [("a", "b"), ("b", "c"), ("a", "c"), ("d", "e"), ("e", "f"), ("d", "f"), ("g", "h")]
TO_S = [("u_1", "s_1"), ("u_1", "s_2"), ("u_2", "s_2"), ("u_2", "s_3"), ("u_3", "s_1"), ("u_3", "s_3"),
        ("a", "s_3"), ("b", "s_1"), ("d", "s_2"), ("e", "s_3"), ("g", "s_1"), ("h", "s_2")]
V = S + ["u_1", "u_2", "u_3"] + list("abcdefgh")
ADJ = adjacency(V, INSIDE + TO_S)
assert len(V) == 14 and odd_count(ADJ, S) - len(S) == 2 == deficiency(ADJ) and nu(ADJ) == 6

POS = {"s_1": (-1.0, 1.0), "s_2": (0.0, 1.0), "s_3": (1.0, 1.0), "u_1": (-2.6, -0.2), "u_2": (-2.0, -0.2),
       "u_3": (-1.4, -0.2), "a": (-0.75, 0.0), "b": (-0.95, -0.6), "c": (-0.3, -0.6), "d": (0.35, 0.0),
       "e": (0.6, -0.6), "f": (0.05, -0.6), "g": (1.6, 0.0), "h": (2.2, 0.0)}
COLOR = {"u_1": "series1", "u_2": "series1", "u_3": "series1", "a": "series2", "b": "series2", "c": "series2",
         "d": "series3", "e": "series3", "f": "series3", "g": "muted", "h": "muted"}

ALT = ("Three dots s1, s2, s3 in a row at the top. Below them: three single dots u1, u2, u3; a triangle a, b, c; a "
       "triangle d, e, f; and an edge g, h drawn in gray. Thin lines join each lower group to some of s1, s2, s3.")


@figure("d3-gmat-barrier", size=(WIDE * 0.75, 1.7), alt=ALT)
def barrier(c):
    for u, v in TO_S:
        edge(c, POS[u], POS[v], color="light")
    for u, v in INSIDE:
        edge(c, POS[u], POS[v], color=COLOR[u], width=style.CURVE)
    for v, p in POS.items():
        lp = "above" if v in S else {"a": "left", "d": "right"}.get(v, "below")
        c.point(p, v, pos=lp, color=COLOR.get(v, "ink"), hollow=v in S, r=2.4)
