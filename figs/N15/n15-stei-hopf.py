"""N15, Chapter 10, fig:stei-hopf. The shell 1 <= |p| <= 2 and an orbit of p -> 2p."""

import numpy as np

from mhb.figlib import figure

ORBIT = [1.5 * 2.0 ** k for k in (-3, -2, -1, 0, 1)]
assert sum(1 <= r <= 2 for r in ORBIT) == 1


def at(r, deg):
    t = np.radians(deg)
    return (r * np.cos(t), r * np.sin(t))


ALT = ("Two circles around the origin of a plane, with the radii 1 and 2. The ring between them is shaded. Seven arrows "
       "go straight outward from the inner circle to the outer one. On a dashed ray from the origin there are five "
       "dots, each twice as far from the origin as the one before. One of them is in the ring and is larger.")


@figure("n15-stei-hopf", size=(3.3, 2.9), alt=ALT)
def draw(a):
    a.view(-2.75, 3.15, -2.55, 2.7)
    a.circle((0, 0), 2, fill="accent", opacity=0.18, color="accent", width=1.2)
    a.circle((0, 0), 1, fill="white", color="accent", width=1.2)
    a.path([(-2.5, 0), (2.7, 0)], width=0.6, arrow="->")
    a.path([(0, -2.4), (0, 2.5)], width=0.6, arrow="->")
    a.label((2.7, 0), "z", pos="right", gap=3)
    a.label((0, 2.5), "w", pos="right", gap=4)
    for d in (68, 112, 146, 202, 236, 292, 326):
        a.arrow(at(1, d), at(2, d), color="ink", width=0.9)
    a.path([(0, 0), at(3.15, 32)], color="muted", width=0.7, dash="dashed")
    for r in ORBIT:
        a.point(at(r, 32), color="accent" if 1 <= r <= 2 else "ink", r=3.2 if 1 <= r <= 2 else 1.9)
    a.label((1, 0), "1", pos="below left", size="footnotesize", gap=3)
    a.label((2, 0), "2", pos="below right", size="footnotesize", gap=3)
