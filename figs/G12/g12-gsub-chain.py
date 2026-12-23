"""G12, Chapter 3, fig:gsub-chain.

The chain SO(2), SO(3), SO(4), SO(5) with the quotients, and the fundamental groups below.

The program checks the dimensions of the spheres, and with random rotations that the first columns of two elements of
SO(n) agree exactly if they differ by an element of SO(n - 1).
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(5)


def special(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)))
    q = q * np.sign(np.diag(r))
    if np.linalg.det(q) < 0:
        q[:, -1] *= -1
    return q


for n in (3, 4, 5):
    assert n * (n - 1) // 2 - (n - 1) * (n - 2) // 2 == n - 1
    for _ in range(20):
        g, b = special(n), special(n - 1)
        h = np.eye(n)
        h[1:, 1:] = b
        assert np.allclose((g @ h)[:, 0], g[:, 0]) and np.isclose(np.linalg.norm(g[:, 0]), 1)
        d = g.T @ (g @ h)
        assert np.allclose(d[0], np.eye(n)[0]) and np.isclose(np.linalg.det(d[1:, 1:]), 1)
ALT = ("A row SO(2), SO(3), SO(4), SO(5) with arrows. Above the arrows are the spheres of dimension 2, 3 and 4. The row "
       "below has the groups Z, Z/2, Z/2, Z/2. The first arrow there is onto, the others are isomorphisms.")


@figure("g12-gsub-chain", size=(FULL, 1.5), alt=ALT)
def chain(ax):
    xs = (0.0, 3.0, 6.0, 9.0)
    for k, x in enumerate(xs):
        ax.label((x, 1.5), f"SO({k + 2})", pos="center")
        ax.label((x, 0), r"\mathbb{Z}" if k == 0 else r"\mathbb{Z}/2", pos="center")
        ax.path([(x, 1.15), (x, 0.38)], color="muted", width=0.5, dash="dashed")
    for k, (x, y) in enumerate(zip(xs[:-1], xs[1:])):
        ax.path([(x + 0.75, 1.5), (y - 0.75, 1.5)], color="ink", width=0.8, arrow="->")
        ax.label(((x + y) / 2, 1.5), f"S^{k + 2}", pos="above", gap=4, color="accent")
        ax.path([(x + 0.75, 0), (y - 0.75, 0)], color="ink" if k else "accent", width=0.8, arrow="->")
        if k:
            ax.label(((x + y) / 2, 0), r"\cong", pos="above", gap=3)
        else:
            ax.text(((x + y) / 2, 0), "onto", pos="above", gap=4)
    ax.label((-0.75, 0), r"\pi_1\colon", pos="left", gap=4)
