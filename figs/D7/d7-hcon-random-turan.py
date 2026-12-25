"""D7, Chapter 12, fig:hcon-random-turan. The part of the edges of a random graph that a largest triangle-free subgraph has. The
sums of edges on the left are the output of TestRandomPart in examples/D7/containers, 200 graphs on 12 vertices for each p.
Checked: for p = 1 the value is the one of Mantel, and the values go down as p goes up and stay above it."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

DATA = [(1275, 1236), (2588, 2358), (3925, 3293), (5237, 4091), (6687, 4876), (7894, 5479), (9144, 6073), (10522, 6652),
        (11867, 7098), (66, 36)]  # the edges and the kept edges for p = 0.1, 0.2, ..., 1
assert DATA[-1] == (12 * 11 // 2, 12 * 12 // 4)
PART = [(i / 10, kept / edges) for i, (edges, kept) in enumerate(DATA, 1)]
assert all(a[1] > b[1] > 0.5 for a, b in zip(PART, PART[1:]))
assert all(abs(edges - 200 * 66 * i / 10) < 100 for i, (edges, _) in enumerate(DATA[:-1], 1))

ALT = ("Two panels with heights from 0.4 to 1. On the left ten points over p from 0.1 to 1 go down from about 0.97 to about 0.55. On "
       "the right, over the exponent a from 0 to 1.5, the value is one half for a below one half and 1 for a above one half. The "
       "part with a above 1 is shaded.")
assert abs(PART[0][1] - 0.97) < 0.005 and abs(PART[-1][1] - 0.55) < 0.005


@figure("d7-hcon-random-turan", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def draw(p, q):
    p.axes(0, 1.08, 0.4, 1.05, xlabel="p", ylabel="", xticks=[0.2, 0.4, 0.6, 0.8, 1], yticks=[0.4, 0.5, 0.6, 0.8, 1], origin=(0, 0.4), over=0)
    p.polyline([(0, 0.5), (1.08, 0.5)], color="muted", width=style.CTRL, dash="dashed")
    for z in PART:
        p.point(z, color="accent", r=2.2)
    q.axes(0, 1.55, 0.4, 1.05, xlabel="a", ylabel="", xticks=[0.5, 1, 1.5], yticks=[0.4, 0.5, 0.6, 0.8, 1], origin=(0, 0.4), over=0)
    q.region([(1, 0.4), (1.5, 0.4), (1.5, 1), (1, 1)], color="grey", k=0.88)
    q.helper((0.5, 0.4), (0.5, 1))
    q.polyline([(0, 0.5), (0.5, 0.5)], color="accent", width=style.CURVE)
    q.polyline([(0.5, 1), (1.5, 1)], color="accent", width=style.CURVE)
    q.point((0.5, 0.5), color="accent", hollow=True, r=2.0)
    q.point((0.5, 1), color="accent", hollow=True, r=2.0)
    q.text((1.25, 0.7), "no triangles", size="footnotesize")
    q.text((0.76, 0.86), "few triangles", size="footnotesize")
