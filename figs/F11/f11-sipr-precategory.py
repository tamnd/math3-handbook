"""F11, Chapter 11, fig:sipr-precategory. Isomorphisms and paths between objects of a precategory.

Three objects a, b, c in a row. From a to b there are two isomorphisms, f along an arc above and f' along the
straight line, drawn as solid arrows. Below them a dashed arc p is a path a = b in the type of objects. From b to c
there is one isomorphism g and no path. Solid arrows are isomorphisms and dashed curves are paths, as in the other
figures of the chapter.

The program checks that the arcs end clear of the names of the objects, that the three curves between a and b are
apart at their middles, and that the labels stay inside the frame.
"""

import numpy as np

from mhb.figlib import figure
from mhb.figlib.tikz import text_size

CM = 1 / 2.54
W, H = 4.25, 1.5
Y = 0.75
OBJ = {"a": np.array([0.4, Y]), "b": np.array([2.4, Y]), "c": np.array([3.85, Y])}
R = 0.1                                          # the curves stop this far from the centre of a name
T = np.linspace(0, 1, 81)


def bezier(p, q, rise):
    """The quadratic curve from p to q whose middle is rise above the chord (below it when rise < 0)."""
    m = (p + q) / 2 + np.array([0, 2 * rise])
    return (1 - T)[:, None] ** 2 * p + 2 * ((1 - T) * T)[:, None] * m + T[:, None] ** 2 * q


def trim(pts, p, q):
    keep = (np.linalg.norm(pts - p, axis=1) > R) & (np.linalg.norm(pts - q, axis=1) > R)
    return pts[keep]


F = trim(bezier(OBJ["a"], OBJ["b"], 0.45), OBJ["a"], OBJ["b"])
F1 = trim(bezier(OBJ["a"], OBJ["b"], 0.0), OBJ["a"], OBJ["b"])
P = trim(bezier(OBJ["a"], OBJ["b"], -0.42), OBJ["a"], OBJ["b"])
G = trim(bezier(OBJ["b"], OBJ["c"], 0.0), OBJ["b"], OBJ["c"])
for curve in (F, F1, P, G):
    assert len(curve) > 40
    assert min(np.linalg.norm(curve - o, axis=1).min() for o in OBJ.values()) > R - 1e-9
assert F[len(F) // 2][1] - F1[len(F1) // 2][1] > 0.4 and F1[len(F1) // 2][1] - P[len(P) // 2][1] > 0.4
assert F[:, 1].max() + 0.2 < H and P[:, 1].min() - 0.2 > 0
for name in OBJ:
    assert text_size(name, "footnotesize")[0] * CM / 2 < R

ALT = ("Three objects a, b and c of a precategory in a row. From a to b there are two solid arrows, an arc f above and "
       "a straight arrow f' in the middle, and below them a dashed arc p. From b to c there is one solid arrow g and "
       "no dashed curve. Solid arrows are isomorphisms, dashed curves are paths.")


@figure("f11-sipr-precategory", size=(W, H), alt=ALT)
def precategory(c):
    c.view(0, W, 0, H)
    for name, p in OBJ.items():
        c.label(p, name, pos="center", size="footnotesize")
    for pts, name in ((F, "f"), (F1, "f'"), (G, "g")):
        c.path(pts, color="series1", width=0.8, arrow="->")
        c.label(pts[len(pts) // 2] + np.array([0, 0.03]), name, pos="above", size="scriptsize", color="series1")
    c.path(P, color="series2", width=0.8, dash="dashed")
    c.label(P[len(P) // 2] - np.array([0, 0.03]), "p", pos="below", size="scriptsize", color="series2")
