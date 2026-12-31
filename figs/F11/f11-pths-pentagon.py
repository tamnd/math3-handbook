"""F11, Chapter 2, fig:pths-pentagon. The five bracketings of four paths and the steps of assoc between them.

A bracketing is a nested pair: ("p", ("q", "r")) is p • (q • r). One step of assoc rewrites one subterm
x • (y • z) into (x • y) • z. The program computes the five bracketings of p, q, r, s, checks that each arrow of the
figure is exactly one such step, and that the two-step side and the three-step side both run from
p • (q • (r • s)) to ((p • q) • r) • s.
"""

import numpy as np

from f11pths import box_exit
from mhb.figlib import figure

W, H = 5.1, 2.2


def brackets(xs):
    """All bracketings of the list xs as nested pairs."""
    if len(xs) == 1:
        return [xs[0]]
    return [(a, b) for k in range(1, len(xs)) for a in brackets(xs[:k]) for b in brackets(xs[k:])]


def steps(t):
    """The terms one assoc step from t: x • (y • z) becomes (x • y) • z at one place."""
    out = []
    if isinstance(t, tuple):
        a, b = t
        if isinstance(b, tuple):
            out.append(((a, b[0]), b[1]))
        out += [(x, b) for x in steps(a)] + [(a, y) for y in steps(b)]
    return out


def tex(t, top=True):
    if not isinstance(t, tuple):
        return t
    s = tex(t[0], False) + r" \bullet " + tex(t[1], False)
    return s if top else "(" + s + ")"


ALL = brackets(["p", "q", "r", "s"])
assert len(ALL) == 5
START, END = ("p", ("q", ("r", "s"))), ((("p", "q"), "r"), "s")
TOP = [START, (("p", "q"), ("r", "s")), END]
BOTTOM = [START, ("p", (("q", "r"), "s")), (("p", ("q", "r")), "s"), END]
assert sorted(map(str, set(TOP) | set(BOTTOM))) == sorted(map(str, ALL))
for side in (TOP, BOTTOM):
    for u, v in zip(side, side[1:]):
        assert v in steps(u), (u, v)
TOP_STEP = [r"\mathrm{assoc}_{p, q, r \bullet s}", r"\mathrm{assoc}_{p \bullet q, r, s}"]
BOTTOM_STEP = [r"\mathrm{ap}_L(\mathrm{assoc}_{q, r, s})", r"\mathrm{assoc}_{p, q \bullet r, s}",
               r"\mathrm{ap}_R(\mathrm{assoc}_{p, q, r})"]

POS = {TOP[0]: (0.75, 1.3), TOP[1]: (2.55, 2.0), TOP[2]: (4.35, 1.3), BOTTOM[1]: (1.3, 0.3), BOTTOM[2]: (3.8, 0.3)}
HALF = (0.68, 0.14)
ALT = ("Five expressions at the corners of a pentagon, joined by arrows. At the upper left p composed with q composed "
       "with r composed with s, brackets to the right. At the top (p composed with q) composed with (r composed with "
       "s). At the upper right the brackets to the left. Two arrows along the top, labelled assoc of p, q and r s, and "
       "assoc of p q, r and s, go from the upper left through the top to the upper right. Three arrows along the "
       "bottom go from the upper left through p composed with ((q composed with r) composed with s) and through "
       "(p composed with (q composed with r)) composed with s to the upper right; they are labelled ap of L on assoc "
       "of q, r, s, then assoc of p, q r, s, then ap of R on assoc of p, q, r.")


@figure("f11-pths-pentagon", size=(W, H), alt=ALT)
def pentagon(c):
    c.view(0, W, 0, H)
    for t, xy in POS.items():
        c.label(xy, tex(t), pos="center", size="footnotesize")
    for side, names, where in ((TOP, TOP_STEP, ("above left", "above right")),
                               (BOTTOM, BOTTOM_STEP, ("below left", "below", "below right"))):
        for k, (u, v) in enumerate(zip(side, side[1:])):
            a, b = np.asarray(POS[u]), np.asarray(POS[v])
            s, e = box_exit(a, HALF, b), box_exit(b, HALF, a)
            d = (e - s) / np.hypot(*(e - s))
            s, e = s + 0.05 * d, e - 0.05 * d
            c.arrow(s, e, color="series1", width=0.7)
            c.label((s + e) / 2, names[k], pos=where[k], color="series1", size="scriptsize", gap=3.0)
