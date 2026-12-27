"""N15, Chapter 3, fig:dhol-definition. A domain and a disc that meets it in two pieces, and the slit disc.

The program checks that the disc V meets the open ring in two pieces, that W lies in the upper piece, and that the two
branches of the root differ below the slit.
"""

import numpy as np

from mhb.figlib import WIDE, figure

IN, OUT, GAP = 0.55, 1.2, np.radians(28)
V, RV = np.array([0.87, 0.0]), 0.75
W, RW = 0.86 * np.array([np.cos(np.radians(44)), np.sin(np.radians(44))]), 0.1


def in_ring(p):
    r, t = np.hypot(p[..., 0], p[..., 1]), np.abs(np.arctan2(p[..., 1], p[..., 0]))
    return (IN < r) & (r < OUT) & (t > GAP)


def in_v(p):
    return np.hypot(p[..., 0] - V[0], p[..., 1] - V[1]) < RV


u = np.linspace(0, 2 * np.pi, 200)
RIM = W + RW * np.column_stack([np.cos(u), np.sin(u)])
assert np.all(in_ring(RIM) & in_v(RIM))
# the middle line and the left half of the ring are outside V, so the two arms meet V in separate pieces
g = np.stack(np.meshgrid(np.linspace(-1.3, 1.7, 301), np.linspace(-1.3, 1.3, 261)), axis=-1)
both = in_ring(g) & in_v(g)
assert np.all(np.abs(g[both][:, 1]) > 0.2) and np.any(g[both][:, 1] > 0) and np.any(g[both][:, 1] < 0)


def upper_piece(n=60):
    """The boundary of the part of the upper arm in V: rays from the start of the arm, cut by V."""
    rows = []
    for t in np.linspace(GAP, np.pi / 2 + 0.4, 400):
        r = np.linspace(IN, OUT, 400)
        p = np.column_stack([r * np.cos(t), r * np.sin(t)])
        k = np.flatnonzero(in_v(p))
        if len(k):
            rows.append((p[k[0]], p[k[-1]]))
    return [*(tuple(a) for a, _ in rows[::4]), *(tuple(b) for _, b in rows[::-4])]


UPPER = upper_piece()
LOWER = [(x, -y) for x, y in UPPER]
x = 0.5
assert np.isclose(np.exp(0.5j * 2 * np.pi) * np.sqrt(x), -np.sqrt(x))

ALT = ("Two pictures. Left: a ring with a gap on the right side, named Omega. A circle V covers the gap and cuts a "
       "piece from each of the two ends. The upper piece C is darker and holds a small white disc W. Right: the unit "
       "disc with a slit from the center to the right. A small circle V has its center on the slit. Its upper half is "
       "darker than its lower half.")


@figure("n15-dhol-definition", size=(WIDE, 2.1), panels=2, alt=ALT)
def definition(a, b):
    a.view(-1.3, 1.8, -1.3, 1.3)
    t = np.linspace(GAP, 2 * np.pi - GAP, 150)
    e = np.column_stack([np.cos(t), np.sin(t)])
    a.region([*map(tuple, OUT * e), *map(tuple, IN * e[::-1])], k=0.86, edge="accent", width=0.8)
    a.region(UPPER, k=0.55)
    a.region(LOWER, k=0.72)
    a.circle(V, RV, color="ink", width=1.0, dash="dashed")
    a.region(list(map(tuple, RIM[:-1])), color="white", k=0, edge="ink", width=0.8)
    a.label((-0.87, 0), r"\Omega", pos="center")
    a.label((1.3, 0.2), "V", pos="center")
    a.label(W, "W", pos="center", size="tiny")
    a.label((0.42, 0.72), "C", pos="center", size="footnotesize")
    b.view(-1.15, 1.3, -1.15, 1.15)
    c = np.linspace(0, 2 * np.pi, 145)
    b.region([(np.cos(s), np.sin(s)) for s in c[:-1]], k=0.86, edge="accent", width=0.8)
    h = np.linspace(0, np.pi, 60)
    b.region([(0.5 + 0.25 * np.cos(s), 0.25 * np.sin(s)) for s in h], k=0.55)
    b.region([(0.5 + 0.25 * np.cos(s), -0.25 * np.sin(s)) for s in h], k=0.72)
    b.segment((0, 0), (1, 0), color="ink", width=1.3)
    b.circle((0.5, 0), 0.25, color="ink", width=1.0, dash="dashed")
    b.label((0, 0), "0", pos="left", size="footnotesize")
    b.label((0.5, 0.25), "V", pos="above", size="footnotesize")
    b.label((-0.5, 0.45), r"\Omega", pos="center")
    a.caption, b.caption = "two pieces", "the slit disc"
