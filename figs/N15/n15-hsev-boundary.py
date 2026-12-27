"""N15, Chapter 1, fig:hsev-boundary. The boundaries of the bidisc and of the ball in the plane of absolute values.

The program checks that (1, tau) lies on the boundary of the bidisc for |tau| <= 1, and that the middle of two different
points of the sphere lies inside the ball.
"""

import numpy as np

from mhb.figlib import WIDE, figure

rng = np.random.default_rng(8)
tau = np.sqrt(rng.random(300)) * np.exp(2j * np.pi * rng.random(300))
assert np.allclose(np.maximum(1.0, np.abs(tau)), 1)
p = rng.normal(size=(300, 4))
p /= np.linalg.norm(p, axis=1)[:, None]
assert np.all(np.linalg.norm((p[1:] + p[:-1]) / 2, axis=1) < 1)

S = 1.6
ALT = ("Two pictures with the axes |z| and |w|. Left: a filled square with the corner (1, 1). Its right side is thick and "
       "has the label flat discs. Its upper side has a normal line. Right: a filled quarter of a disc with radius 1. Its "
       "boundary is an arc that is curved everywhere. A dashed chord between two points of the arc lies inside.")


@figure("n15-hsev-boundary", size=(WIDE, 1.95), panels=2, alt=ALT)
def boundary(a, b):
    for c in (a, b):
        c.view(-0.3, 3.0, -0.45, 2.3)
        c.axes(0, 2.2, 0, 1.9, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(), zero="",
               over=0.2)
        c.label((S, 0), "1", pos="below", size="footnotesize")
        c.label((0, S), "1", pos="left", size="footnotesize")
    a.region([(0, 0), (S, 0), (S, S), (0, S)], k=0.85)
    a.segment((0, S), (S, S), color="accent", width=0.9)
    a.segment((S, 0), (S, S), color="accent", width=2.6)
    a.text((S + 0.08, 0.85 * S), "flat discs", pos="right", size="footnotesize", color="accent")
    t = np.linspace(0, np.pi / 2, 80)
    arc = np.column_stack([S * np.cos(t), S * np.sin(t)])
    b.region([(0, 0), *map(tuple, arc)], k=0.85)
    b.path(arc, color="accent", width=1.6)
    u, v = (S * np.cos(0.35), S * np.sin(0.35)), (S * np.cos(1.2), S * np.sin(1.2))
    b.segment(u, v, color="ink", width=0.7, dash="dashed")
    b.points([u, v], r=1.8)
    a.caption, b.caption = "bidisc", "ball"
