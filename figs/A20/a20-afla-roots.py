"""A20, Chapter 5, fig:afla-roots. The roots of the affine algebra of sl_3 in the layers n = -1, 0, 1, drawn in an
oblique view: the root alpha + n delta sits over the point alpha of the plane of A_2 at the height n. The program takes
the weights of t^n E_ij (i != j) and of t^n h (h diagonal) under h-dot + C K + C d, that is eps_i - eps_j + n delta
and n delta, counts them with multiplicity, and computes the squared length with (eps_i | eps_j) = delta_ij and
(delta | anything) = 0. Checked: in each layer n != 0 there are six real roots of multiplicity 1 and squared length 2
and the root n delta of multiplicity 2 = l and squared length 0; in layer 0 there are the six roots of A_2 and 0 is no
root; alpha_0 = delta - theta with theta = eps_1 - eps_3 lies in layer 1."""
import os
import sys
from collections import Counter
from math import sqrt

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

N = 3
LAYERS = (-1, 0, 1)


def eps(i):
    return tuple(int(k == i) for k in range(1, N + 1))


def weight(i, j, n):
    """The weight of t^n E_ij: (coefficients on eps_1..eps_3, coefficient of delta)."""
    return (tuple(a - b for a, b in zip(eps(i), eps(j))), n)


MULT = Counter()
for n in LAYERS:
    for i in range(1, N + 1):
        for j in range(1, N + 1):
            if i != j:
                MULT[weight(i, j, n)] += 1
    if n != 0:
        MULT[((0, 0, 0), n)] += N - 1


def sq(w):
    return sum(x * x for x in w[0])


for n in LAYERS:
    real = [w for w in MULT if w[1] == n and w[0] != (0, 0, 0)]
    assert len(real) == 6 and all(MULT[w] == 1 and sq(w) == 2 for w in real)
    assert (MULT[((0, 0, 0), n)] == 2) == (n != 0)
THETA = (1, 0, -1)
ALPHA0 = (tuple(-x for x in THETA), 1)
assert MULT[ALPHA0] == 1


def plane(v):
    """Coordinates of sum v_k eps_k in the plane of A_2: alpha_1 = (1, 0), alpha_2 = (-1/2, sqrt(3)/2)."""
    a1, a2 = v[0], v[0] + v[1]            # v = a1 alpha_1 + a2 alpha_2 when sum v = 0
    return (a1 - a2 / 2, a2 * sqrt(3) / 2)


SQUASH, RISE = 0.42, 1.5


def screen(w):
    x, y = plane(w[0])
    return (x, SQUASH * y + RISE * w[1])


ALT = ("Three flattened hexagons stacked one above the other, for the layers n = -1, 0, 1, joined by a vertical line "
       "through their centres labelled delta. The six corners of each hexagon are filled dots, the real roots alpha "
       "plus n delta. The centres of the top and bottom hexagons are hollow rings labelled 2, the root n delta of "
       "multiplicity 2; the centre of the middle hexagon has a small cross, since 0 is no root. Three dots are marked "
       "in the accent colour: alpha_1 and alpha_2 on the middle hexagon and alpha_0 = delta - theta on the top one.")


@figure("a20-afla-roots", size=(3.2, 3.35), aspect="equal", alt=ALT)
def draw(c):
    c.view(-2.3, 2.0, -2.15, 2.3)
    c.segment((0, -2.0), (0, 2.0), color="muted", width=0.5)
    c.label((0, 2.0), r"\delta", pos="above", size="footnotesize")
    order = [(1, 0, -1), (1, -1, 0), (0, -1, 1), (-1, 0, 1), (-1, 1, 0), (0, 1, -1)]
    for n in LAYERS:
        ring = [screen((v, n)) for v in order]
        c.polygon(ring, color="muted", width=0.4)
        for v in order:
            p = screen((v, n))
            c.point(p, r=2.0)
        if n != 0:
            c.point(screen(((0, 0, 0), n)), r=2.6, hollow=True)
            c.label(screen(((0, 0, 0), n)), "2", pos="right", size="scriptsize")
        else:
            c.segment((-0.07, -0.07), (0.07, 0.07), color="ink", width=0.6)
            c.segment((-0.07, 0.07), (0.07, -0.07), color="ink", width=0.6)
        c.label((-1.45, RISE * n), "n = %d" % n, pos="left", size="scriptsize")
    marks = {((1, -1, 0), 0): (r"\alpha_1", "right"), ((0, 1, -1), 0): (r"\alpha_2", "above"),
             (ALPHA0[0], 1): (r"\alpha_0", "below left")}
    for w, (name, pos) in marks.items():
        assert MULT[w] == 1
        c.point(screen(w), r=2.4, color="accent")
        c.label(screen(w), name, pos=pos, size="scriptsize")
