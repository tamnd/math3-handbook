"""Helpers for the pictures of duals in F14, Chapter 6.

A bent strand has pieces at the places X, X + STEP, ... from left to right. It comes from above at one end and leaves
below at the other end. A turn at the height HIGH is a coevaluation and a turn at the height LOW is an evaluation.
`zigzag_types` checks the names of the pieces: a coevaluation goes to an object and its dual, in this order, and an
evaluation starts from the dual and the object. `loop` draws a closed strand with its two turns.
"""

from __future__ import annotations

from _strings14 import strand, turn

TOP, LOW, HIGH, H = 3.0, 1.0, 2.0, 0.55
X, STEP = 0.6, 0.9


def places(n: int, x0: float = 0.0):
    return [x0 + X + STEP * k for k in range(n)]


def bent(xs, enters: str = "left"):
    """Points of a strand with an odd number of pieces at the places xs. It enters above on the given side."""
    ys = list(xs) if enters == "left" else list(reversed(xs))
    pts = [(ys[0], TOP), (ys[0], LOW)]
    for k, (p, q) in enumerate(zip(ys, ys[1:])):
        arc = turn(min(p, q), max(p, q), LOW if k % 2 == 0 else HIGH, -H if k % 2 == 0 else H)
        pts += arc if p < q else arc[::-1]
    return pts + [(ys[-1], 0.0)]


def star(name: str) -> str:
    return name[:-2] if name.endswith("^*") else name + "^*"


def zigzag_types(names, enters: str = "left"):
    """Check the types of the turns for the names of the pieces from left to right."""
    n = len(names)
    first = 0 if enters == "left" else 1               # the first pair of neighbours that a turn at the bottom joins
    for k in range(n - 1):
        a, b = names[k], names[k + 1]
        if (k - first) % 2 == 0:
            assert a == star(b) and a.endswith("^*"), ("ev", a, b)
        else:
            assert b == star(a) and b.endswith("^*"), ("coev", a, b)


def loop(c, x0: float, x1: float, low: float, high: float, h: float = H, top: str = "ink", bottom: str = "ink"):
    """A closed strand between the places x0 and x1, with a colour for each of its two turns."""
    strand(c, [(x0, low), (x0, high)])
    strand(c, [(x1, low), (x1, high)])
    strand(c, turn(x0, x1, high, h), color=top)
    strand(c, turn(x0, x1, low, -h), color=bottom)
