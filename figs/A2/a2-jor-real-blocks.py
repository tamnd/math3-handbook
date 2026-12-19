"""A2, Chapter 6, fig:jor-real-blocks. The real Jordan block C_2(a, b) and a solution of x' = C_2(-0.3, 2) x.

Left: the 4 x 4 pattern, with C = [[a, -b], [b, a]] twice on the diagonal and I_2 above. Right: the first two
coordinates of e^{t C_2} e_3, which are t e^{-0.3 t} (cos 2t, sin 2t). The method: the program computes e^{tC_2}
with the series at a few times and checks the closed formula, then draws the closed formula for t in [0, 20].
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

a, b = -0.3, 2.0
C = np.array([[a, -b], [b, a]])
C2 = np.block([[C, np.eye(2)], [np.zeros((2, 2)), C]])


def expm(m, terms=80):
    s, term = np.eye(len(m)), np.eye(len(m))
    for j in range(1, terms):
        term = term @ m / j
        s = s + term
    return s


for t in (0.5, 1.7, 3.0):
    x = expm(t * C2) @ np.array([0, 0, 1, 0])
    assert np.allclose(x[:2], t * math.exp(a * t) * np.array([math.cos(b * t), math.sin(b * t)]), atol=1e-9)

ENTRIES = [["a", "-b", "1", "0"], ["b", "a", "0", "1"], ["0", "0", "a", "-b"], ["0", "0", "b", "a"]]

ALT = ("Two panels. Left: a 4 by 4 grid with two shaded 2 by 2 squares on the diagonal, each holding a, minus b, b, "
       "a. The 2 by 2 square at the top right holds the identity, 1 and 0 over 0 and 1. The other entries are 0. "
       "Right: a spiral that starts at the origin, winds outward for a few turns, and then winds back in to the "
       "origin.")


@figure("a2-jor-real-blocks", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def real_blocks(c1, c2):
    s = 0.55
    for i0 in (0, 2):
        c1.region([(i0 * s, -i0 * s), ((i0 + 2) * s, -i0 * s), ((i0 + 2) * s, -(i0 + 2) * s),
                   (i0 * s, -(i0 + 2) * s)], color="accent", edge="accent")
    c1.polygon([(2 * s, 0), (4 * s, 0), (4 * s, -2 * s), (2 * s, -2 * s)], color="muted", width=0.6, dash="dashed")
    c1.polygon([(0, 0), (4 * s, 0), (4 * s, -4 * s), (0, -4 * s)], color="muted", width=0.4)
    for i in range(4):
        for j in range(4):
            e = ENTRIES[i][j]
            muted = e == "0" and not (i < 2 <= j)
            c1.label(((j + 0.5) * s, -(i + 0.5) * s), e, pos="center", size="scriptsize" if muted else "footnotesize",
                     color="muted" if muted else "ink")
    c1.caption = "$C_2(a, b)$"
    t = np.linspace(0, 20, 2000)
    r = t * np.exp(a * t)
    c2.axes(-1.35, 1.35, -1.35, 1.35, xlabel="x_1", ylabel="x_2", xticks=[-1, 1], yticks=[-1, 1], over=0.12,
            zero="", xticklabels=["", "1"], yticklabels=["", "1"])  # the spiral runs through the -1 labels
    c2.curve(np.column_stack([r * np.cos(b * t), r * np.sin(b * t)]), color="accent")
    c2.caption = "$(x_1, x_2)$ for $\\mathbf{x}(0) = e_3$"
