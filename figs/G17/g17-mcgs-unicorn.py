r"""G17, Chapter 10, fig:mcgs-unicorn.

A sphere, drawn as the plane with a point at infinity, with six marked points: the ends of a, the ends of b, p and q. The arc a lies on
the horizontal axis, and b is made of straight pieces and half circles that cross a at right angles.
"""

import math

from mhb.figlib import FULL, figure

X = {1: 1.5, 2: 2.8, 3: 4.1}
RAD = (X[2] - X[1]) / 2
ALPHA, OTHER_A, BETA, OTHER_B = (0.0, 0.0), (5.5, 0.0), (X[3], 1.1), (X[1], -1.1)
P, Q = (X[3] - RAD, -0.3), (X[2] - RAD, 0.3)


def half(cx, up, n=60):
    """The half circle from cx + RAD to cx - RAD above or below the axis."""
    s = 1 if up else -1
    return [(cx + RAD * math.cos(math.pi * i / n), s * RAD * math.sin(math.pi * i / n)) for i in range(n + 1)]


BELOW, ABOVE = half(P[0], False), half(Q[0], True)
# b from beta: down through pi_3, below p and up through pi_2, above q and down through pi_1
B_TO = {3: [BETA, (X[3], 0)]}
B_TO[2] = B_TO[3] + BELOW[1:]
B_TO[1] = B_TO[2] + ABOVE[1:]
B = B_TO[1] + [OTHER_B]
assert math.dist(B_TO[2][-1], (X[2], 0)) < 1e-9 and math.dist(B_TO[1][-1], (X[1], 0)) < 1e-9


def unicorn(k):
    """The unicorn arc [alpha, pi_k]_a and [pi_k, beta]_b. The two pieces meet only in pi_k."""
    assert all(X[j] > X[k] for j in X if j > k)
    return [ALPHA] + B_TO[k][::-1]


ALT = ("Four pictures with the same six marked points. First: a horizontal arc a from alpha to the right, and an arc b that starts at beta "
       "at the upper right and winds through a three times, at pi 3, pi 2 and pi 1. Second to fourth: an arc that follows a from alpha to "
       "pi 3, pi 2 or pi 1 and then follows b back to beta. The arcs a and b are grey there.")


@figure("g17-mcgs-unicorn", size=(FULL, 2.55), panels=4, cols=2, share=True, alt=ALT)
def path(*panels):
    for k, c in zip((0, 3, 2, 1), panels):
        c.view(-0.45, 5.9, -1.35, 1.35)
        c.path([ALPHA, OTHER_A], color="ink" if k == 0 else "light", width=1.2 if k == 0 else 1.0)
        c.path(B, color="accent" if k == 0 else "light", width=1.2 if k == 0 else 1.0)
        if k:
            c.path(unicorn(k), color="accent", width=1.6)
        for z in (OTHER_A, OTHER_B):
            c.point(z, r=1.7)
        c.point(ALPHA, r"\alpha", pos="below", r=1.7)
        c.point(BETA, r"\beta", pos="right", r=1.7)
        c.point(P, "p", pos="right", r=1.7, size="footnotesize", gap=2.4)
        c.point(Q, "q", pos="right", r=1.7, size="footnotesize", gap=2.4)
        for j in X if k == 0 else (k,):
            c.point((X[j], 0), r=1.4, hollow=True)
            c.label((X[j], 0), rf"\pi_{j}", pos="below right" if j != 2 else "above right", size="footnotesize", gap=2.6)
        if k == 0:
            c.label((0.7, 0), "a", pos="above")
            c.label((X[1], -0.75), "b", pos="left", color="accent")
        else:
            c.label((0.7, 0), f"c_{4 - k}", pos="above", color="accent")
