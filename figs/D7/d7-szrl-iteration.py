"""D7, Chapter 4, fig:szrl-iteration. The energy of the partition through six steps of the function Greedy in
examples/D7/regularity, for the random graph Hidden(BLOCKS, 80, 1) with 240 vertices and eta = 0.02.

The energies of the steps are the output of the Go program. This program builds the same graph and checks the values
that it can compute from the graph: the energy of one part, the energy of the hidden groups, and the density.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from szrlkit import BLOCKS, density, energy, hidden  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

Q = [0.2209, 0.2625, 0.3071, 0.3098, 0.3108, 0.3129, 0.3135]
G, GROUP = hidden(BLOCKS, 80, 1)
V = list(range(240))
D = density(G, V, V)
HID = energy(G, [[v for v in V if GROUP[v] == i] for i in range(3)])
assert abs(D - 0.4700) < 5e-5 and abs(HID - 0.3107) < 5e-5 and abs(energy(G, [V]) - Q[0]) < 5e-5
assert all(x < y < D for x, y in zip(Q, Q[1:]))

ALT = ("A plot of the energy against the steps 0 to 6. Seven dots joined by lines rise from 0.22 to 0.26 and 0.31 and then "
       "stay almost level. A dashed line at 0.311 runs through the last dots, a dotted line lies at 0.470, and a solid "
       "line far above lies at 1.")


@figure("d7-szrl-iteration", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 6.3, 0, 1.05, xlabel="s", ylabel="q", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.2, 0.4, 0.6, 0.8, 1], over=0.07)
    c.segment((0, 1), (6.3, 1), color="ink", width=style.VECTOR)
    c.segment((0, D), (6.3, D), color="ink", width=style.VECTOR, dash="dotted")
    c.segment((0, HID), (6.3, HID), color="ink", width=style.CTRL, dash="dashed")
    c.label((5.0, D), "d(V,V)", pos="above", size="footnotesize")
    c.curve(list(enumerate(Q)))
    for s, q in enumerate(Q):
        c.point((s, q), color="accent", r=2.2)
