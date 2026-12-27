"""N15, Chapter 6, fig:lvpb-union. An increasing union of domains and the logarithm of the distance to the boundary.

The program finds the distance on a fine grid of boundary points and checks the values of the text and that the
functions decrease with k.
"""

import numpy as np

from mhb.figlib import WIDE, figure

W0, END, TOP = 0.8, 1.1, 4.6
KS = (1, 4, 16, np.inf)
LINES = {1: ("solid", "ink"), 4: ("dashed", "ink"), 16: ("dotted", "ink"), np.inf: ("solid", "accent")}
grid = np.concatenate([np.linspace(1e-3, 3, 60001)])


def edge(r, k):
    return 1 / np.sqrt(r ** 2 + 1 / k)


def distance(r, k):
    q = np.concatenate([[0.0], grid]) if np.isfinite(k) else grid
    return np.sqrt(np.min((q - r) ** 2 + (edge(q, k) - W0) ** 2))


assert np.allclose([distance(0, k) for k in KS], (0.200, 0.769, 0.882, 0.917), atol=5e-4)
assert np.isclose(edge(0.75, 1), W0) and all(edge(END, k) > W0 for k in KS[1:])
x = np.linspace(0, END, 111)
D = {k: np.array([distance(r, k) if W0 * np.sqrt(r ** 2 + 1 / k) < 1 else 0 for r in x]) for k in KS}
assert all(np.all(D[k] <= D[l] + 1e-9) for k, l in zip(KS, KS[1:]))

ALT = ("Two charts. Left: the axes |z| and |w|. Three curves start on the vertical axis at the heights 1, 2 and 4 and "
       "fall to the right. A fourth curve lies above them and has the vertical axis as an asymptote. The region under "
       "it is shaded. A thick horizontal segment starts at the height 0.8 on the vertical axis. Right: four curves of "
       "the function -log d over the points of the segment, one below the other. The first goes up without bound at "
       "0.75. The other three go up to the right.")


@figure("n15-lvpb-union", size=(WIDE * 1.1, 2.5), panels=2, aspect="auto", share=False, alt=ALT)
def union(a, b):
    a.view(-0.35, 3.05, -0.6, 5.15)
    r = np.linspace(1 / 4.5, 2.6, 160)
    a.region([(0, 0), (0, 4.5), *zip(r, 1 / r), (2.6, 0)], k=0.86)
    a.axes(0, 2.6, 0, 4.5, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(1, 2), yticks=(1, 2, 4),
           zero="", over=0.15)
    b.view(-0.16, 1.42, -0.12 * TOP, 1.13 * TOP)
    b.axes(0, 1.14, 0, TOP, xlabel=r"\lvert z \rvert", ylabel="", xticks=(0.75,), yticks=(1, 2, 3, 4), zero="0",
           over=0.08)
    b.path([(0.75, 0), (0.75, TOP)], color="muted", width=0.6, dash="dashed")
    for k in KS:
        dash, col = LINES[k]
        q = r if np.isinf(k) else np.linspace(0, 2.6, 120)
        a.path(np.column_stack([q, edge(q, k)]), color=col, width=1.2, dash=dash)
        t = x if k != 1 else np.concatenate([np.linspace(0, 0.7, 60), 0.75 - np.geomspace(0.05, 1e-3, 60)])
        d = D[k] if k != 1 else np.array([distance(s, 1) for s in t])
        ok = -np.log(d) <= TOP
        b.path(np.column_stack([t[ok], -np.log(d[ok])]), color=col, width=1.2, dash=dash)
    a.path([(0, W0), (END, W0)], color="ink", width=2.4)
    a.label((1.75, 0.22), "k = 1", pos="center", size="footnotesize")
    a.label((1.3, 3.0), r"\Omega", pos="center", color="accent")
    a.path([(1.12, 2.75), (0.47, 2.1)], color="muted", width=0.5)
    b.label((0.6, 3.3), "k = 1", pos="left", size="footnotesize")
    for k, s in ((4, "k = 4"), (16, "k = 16"), (np.inf, r"\Omega")):
        b.label((END, -np.log(D[k][-1]) + (0.12 if k == 16 else -0.12 if k > 16 else 0)), s, pos="right",
                size="footnotesize", color=LINES[k][1], gap=3)
    a.caption, b.caption = "the domains", r"$-\log d$ on the segment"
