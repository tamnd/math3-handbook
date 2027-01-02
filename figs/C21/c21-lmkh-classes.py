"""The known inclusions among the classes of total search problems in C21 Chapter 4 (@sec:lmkh-classes).

FP lies in PPAD and in PLS, and both lie in TFNP. The bimatrix games are complete for PPAD (Daskalakis, Goldberg
and Papadimitriou 2009; Chen, Deng and Teng 2009), and the pure equilibria of congestion games are complete for
PLS (Fabrikant, Papadimitriou and Talwar 2004). The program checks that the drawn sets nest as the inclusions say.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

# The sets: TFNP is a round rectangle, PPAD and PLS are ellipses, FP is a disk in both ellipses.
BOX = (0.0, 0.0, 6.6, 3.3)
PPAD = ((2.2, 1.5), 2.05, 1.15)
PLS = ((4.4, 1.5), 2.05, 1.15)
FP = ((3.3, 1.5), 0.4)


def ellipse(e, n=160):
    (cx, cy), a, b = e
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([cx + a * np.cos(t), cy + b * np.sin(t)], axis=1)


def inside_ellipse(p, e):
    (cx, cy), a, b = e
    return ((p[0] - cx) / a) ** 2 + ((p[1] - cy) / b) ** 2 < 1


def inside_box(p, box, margin=0.05):
    x0, y0, x1, y1 = box
    return x0 + margin < p[0] < x1 - margin and y0 + margin < p[1] < y1 - margin


def disk(c, r, n=72):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([c[0] + r * np.cos(t), c[1] + r * np.sin(t)], axis=1)


# FP lies in PPAD and in PLS; PPAD and PLS lie in TFNP; neither ellipse lies in the other.
assert all(inside_ellipse(p, PPAD) and inside_ellipse(p, PLS) for p in disk(*FP))
assert all(inside_box(p, BOX) for p in ellipse(PPAD))
assert all(inside_box(p, BOX) for p in ellipse(PLS))
assert not all(inside_ellipse(p, PLS) for p in ellipse(PPAD))
assert not all(inside_ellipse(p, PPAD) for p in ellipse(PLS))

# The places of the words: each name sits in its own set and outside the other sets.
NAMES = {
    r"\mathrm{TFNP}": (0.55, 3.0),
    r"\mathrm{PPAD}": (1.25, 1.85),
    r"\mathrm{PLS}": (5.35, 1.85),
    r"\mathrm{FP}": FP[0],
}
WORDS = {"bimatrix games": (1.25, 1.15), "congestion games": (5.35, 1.15)}
# The longest line of words (in Vietnamese) is about 1.6 units wide: its two ends stay in its own ellipse only.
HALF_WIDTH = 0.8
x, y = WORDS["bimatrix games"]
for p in (NAMES[r"\mathrm{PPAD}"], (x - HALF_WIDTH, y), (x + HALF_WIDTH, y)):
    assert inside_ellipse(p, PPAD) and not inside_ellipse(p, PLS)
x, y = WORDS["congestion games"]
for p in (NAMES[r"\mathrm{PLS}"], (x - HALF_WIDTH, y), (x + HALF_WIDTH, y)):
    assert inside_ellipse(p, PLS) and not inside_ellipse(p, PPAD)
assert not inside_ellipse(NAMES[r"\mathrm{TFNP}"], PPAD) and not inside_ellipse(NAMES[r"\mathrm{TFNP}"], PLS)


ALT = ("A round rectangle marked TFNP holds two ellipses that overlap, marked PPAD and PLS. A small disk "
       "marked FP lies in the overlap. The words bimatrix games are in the PPAD ellipse, and the words "
       "congestion games are in the PLS ellipse.")


@figure("c21-lmkh-classes", size=(WIDE, 2.3), aspect="equal", alt=ALT)
def classes(p):
    p.view(-0.1, 6.7, -0.1, 3.4)
    p.rounded_rect(*BOX, 0.35, color="muted")
    p.path(ellipse(PPAD), color="ink", closed=True)
    p.path(ellipse(PLS), color="ink", closed=True)
    p.region(disk(*FP), color="accent")
    p.circle(FP[0], FP[1], color="accent")
    for name, q in NAMES.items():
        p.label(q, name, pos="center")
    for words, q in WORDS.items():
        p.text(q, words, size="small")
