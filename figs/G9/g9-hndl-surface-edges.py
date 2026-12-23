"""G9, Chapter 7, fig:hndl-surface-edges. The two edges of a strip on a disc.

The strip has the middle line r = 1 over the edge y = 0 of the disc, with the angle x from 180 to 0 degrees. Its edges are the
points r = 1 + w cos(g(x)) and r = 1 - w cos(g(x)). (a) g = 0. (b) g grows from 0 to pi around the top, so the strip has a half
turn. The program checks which sides of the feet each edge joins.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

W, BACK = 0.26, 0.10
X = np.linspace(math.pi, 0, 181)


def edges(twisted):
    s = np.clip((X - math.radians(125)) / math.radians(-70), 0, 1)
    g = math.pi * s * s * (3 - 2 * s) if twisted else 0 * X
    out = []
    for sign in (1, -1):
        r = 1 + sign * W * np.cos(g)
        out.append(np.stack([r * np.cos(X), r * np.sin(X)], axis=1))
    return out


def sides(edge):
    """The sides of the feet at the two ends of an edge: the left foot is at x = -1 and the right one at x = 1."""
    return "left" if edge[0, 0] < -1 else "right", "left" if edge[-1, 0] < 1 else "right"


assert [sides(c) for c in edges(False)] == [("left", "right"), ("right", "left")]
assert [sides(c) for c in edges(True)] == [("left", "left"), ("right", "right")]

ALT = ("Two panels. Each shows a strip b like an arch over the edge of a disc. On the left the strip is flat. Its outer edge and its "
       "inner edge have different colours. On the right the strip has a half turn at the top, where the two edges cross, and each "
       "edge arrives on the same side of the foot as it started.")


def draw(ax, twisted):
    ax.view(-1.75, 1.75, -0.5, 1.5)
    ax.region([(-1.75, 0), (1.75, 0), (1.75, -0.5), (-1.75, -0.5)], color="muted", k=0.84)
    ax.segment((-1.75, 0), (1.75, 0), color="muted", width=1.0)
    p, q = edges(twisted)
    m = len(X) // 2
    if twisted:
        ax.region(np.concatenate([p[:m + 1], q[:m + 1][::-1]]), color="muted", k=0.72)
        ax.region(np.concatenate([p[m:], q[m:][::-1]]), color="muted", k=0.90)
    else:
        ax.region(np.concatenate([p, q[::-1]]), color="muted", k=0.72)
    ax.path(q, color="series2", width=1.7)
    if twisted:
        ax.path(p[m - 3:m + 4], color="white", width=4.0)
    ax.path(p, color="series1", width=1.7)
    for c, colour in ((p, "series1"), (q, "series2")):
        for end in (c[0], c[-1]):
            ax.point(end, color=colour, r=2.3)
    ax.label((-math.cos(math.radians(35)), math.sin(math.radians(35))), "b", pos="center")
    ax.label((0, -0.27), "D", pos="center")


@figure("g9-hndl-surface-edges", size=(FULL * 0.9, 1.45), panels=2, share=True, alt=ALT)
def surface_edges(a, b):
    draw(a, False)
    draw(b, True)
