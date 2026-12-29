"""A20, Chapter 2, fig:kmal-tensor-module. The tensor module T(V) of Section 2.3 for n = 2, words of degree at most 2.
A word sits at its degree (k_1, k_2), drawn with k_1 + k_2 going down and k_2 - k_1 going right. The program applies
the maps of Section 2.3 to the words: f_i(a) = v_i a and e_i(v_j a) = v_j e_i(a) + delta_ij <wt a, alpha_i^vee> a, for
the matrix of sl_3 and a weight lambda with <lambda, alpha_1^vee> = 5/2 and <lambda, alpha_2^vee> = 7/3, chosen so
that no coefficient vanishes by accident. An arrow is drawn for each nonzero term. Checked: e_1(v_2 v_1) = l v_2 and
e_1(v_1 v_2) = (l - a_12) v_2 with l = 5/2, as in the check of Section 2.3, and [e_i, f_j] = delta_ij h_i on every
word of degree at most 1."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

import math  # noqa: E402
from fractions import Fraction  # noqa: E402
from itertools import product  # noqa: E402

A = ((2, -1), (-1, 2))
LAM = (Fraction(5, 2), Fraction(7, 3))
WORDS = [w for k in range(3) for w in product((0, 1), repeat=k)]


def pair(i, w):
    """<wt w, alpha_i^vee> for the weight lambda - sum of alpha_c over the letters c of w."""
    return LAM[i] - sum(A[i][c] for c in w)


def e(i, w):
    if not w:
        return {}
    out = {(w[0],) + u: c for u, c in e(i, w[1:]).items()}
    if w[0] == i:
        out[w[1:]] = out.get(w[1:], 0) + pair(i, w[1:])
    return {u: c for u, c in out.items() if c}


F_ARROWS = [(w, (i,) + w, i) for w in WORDS if len(w) < 2 for i in (0, 1)]
E_ARROWS = [(w, u, i) for w in WORDS for i in (0, 1) for u in e(i, w)]
assert e(0, (1, 0)) == {(1,): LAM[0]} and e(0, (0, 1)) == {(1,): LAM[0] - A[0][1]}
for w in WORDS:
    if len(w) < 2:
        for i, j in product((0, 1), repeat=2):
            lhs = e(i, (j,) + w)
            for u, c in e(i, w).items():
                lhs[(j,) + u] = lhs.get((j,) + u, 0) - c
            lhs = {u: c for u, c in lhs.items() if c}
            assert lhs == ({w: pair(i, w)} if i == j and pair(i, w) else {})
assert len(F_ARROWS) == 6 and len(E_ARROWS) == 8
assert all(len(u) == len(w) - 1 for w, u, _ in E_ARROWS)


def place(w):
    k1, k2 = w.count(0), w.count(1)
    x = 1.25 * (k2 - k1)
    if k1 == k2 == 1:
        x = -0.6 if w == (0, 1) else 0.6
    return (x, -1.0 * (k1 + k2))


def name(w):
    return r" \otimes ".join(f"v_{c + 1}" for c in w) if w else "1"


ALT = ("A diagram of seven words in three rows. The top row holds the word 1. The middle row holds v1 on the left and "
       "v2 on the right. The bottom row holds v1 tensor v1, then v1 tensor v2 and v2 tensor v1 side by side in the "
       "middle, then v2 tensor v2. Solid arrows f1 go down to the left and add the letter v1 in front; solid arrows f2 "
       "go down to the right and add v2. Dashed arrows e1 and e2 go back up by one row.")

GAP = 0.27
OFF = 0.06


def ends(p, q, side):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    nx, ny = -uy * side * OFF, ux * side * OFF
    return (p[0] + GAP * ux + nx, p[1] + GAP * uy + ny), (q[0] - GAP * ux + nx, q[1] - GAP * uy + ny)


@figure("a20-kmal-tensor-module", size=(FULL, 2.1), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-3.2, 3.2, -2.35, 0.3)
    for w, u, i in F_ARROWS:
        p, q = ends(place(w), place(u), 1)
        c.arrow(p, q, color="accent", width=0.8)
    for w, u, i in E_ARROWS:
        p, q = ends(place(w), place(u), 1)
        c.arrow(p, q, color="muted", width=0.6, dash="dashed")
    for w in WORDS:
        c.label(place(w), name(w), pos="center", size="footnotesize")
    for i, (fpos, epos) in enumerate((("below right", "above left"), ("above right", "below left"))):
        p, q = ends(place(()), place((i,)), 1)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), f"f_{i + 1}", pos=fpos, size="scriptsize", color="accent",
                gap=3.0)
        p, q = ends(place((i,)), place(()), 1)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), f"e_{i + 1}", pos=epos, size="scriptsize", color="muted",
                gap=3.0)
