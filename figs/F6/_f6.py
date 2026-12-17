"""Helpers for the figures of F6 Category Theory.

A commutative diagram is a set of objects at places of the plane and arrows between them. The helper `Diagram` puts
each object at its place as a label, and draws each arrow from the edge of the label of its source to the edge of the
label of its target, with its name on one side. An arrow can be straight or bent, solid or dashed: a dashed arrow is
one that a universal property gives, "there is exactly one". A loop is an arrow from an object to itself.

The figures check what they show on small finite data: a program builds the morphisms of a finite category as
tables, composes them, and asserts the equations that the diagram claims. The helpers for that are `compose`,
`poset_morphisms` and `Perm`.
"""

from __future__ import annotations

import math
from itertools import product

import numpy as np

from mhb.figlib import style

TEXT = 0.075        # the half width of one character of a label, in units of the diagram
HALF_H = 0.17       # the half height of a label, in units of the diagram
GAP = 0.06          # the space between the end of an arrow and the edge of a label


def _visible(tex: str) -> int:
    """The number of characters that a label shows, from its TeX: a command counts as one character."""
    import re
    s = re.sub(r"\\(mathsf|mathrm|mathcal|mathbb|operatorname|text|bar|overline)\b", "", tex)
    s = re.sub(r"\\[a-zA-Z]+", "x", s)
    s = re.sub(r"[{}_^\\ ]", "", s)
    return max(len(s), 1)


class Diagram:
    """A commutative diagram on a canvas c. Objects are added with obj(key, (x, y), tex) and arrows with arr."""

    def __init__(self, c, size: str = "small", label_size: str = "footnotesize"):
        self.c = c
        self.size = size
        self.label_size = label_size
        self.at: dict[str, np.ndarray] = {}
        self.half: dict[str, tuple[float, float]] = {}

    def obj(self, key: str, p, tex: str | None = None, color: str = "ink", dot: bool = False):
        """An object at p, shown as its TeX (the key by default). With dot=True it is a dot with the label beside."""
        p = np.asarray(p, dtype=float)
        self.at[key] = p
        tex = key if tex is None else tex
        if dot:
            self.c.point(p, color=color, r=2.0)
            self.half[key] = (0.07, 0.07)
            if tex:
                self.c.label(p, tex, pos="below", color=color, size=self.size)
        else:
            self.c.label(p, tex, pos="center", color=color, size=self.size)
            self.half[key] = (0.05 + TEXT * _visible(tex), HALF_H)
        return p

    def _exit(self, key: str, d: np.ndarray) -> float:
        """How far from the centre of an object a ray in the direction d leaves the box of its label."""
        hw, hh = self.half[key]
        tx = hw / abs(d[0]) if abs(d[0]) > 1e-9 else math.inf
        ty = hh / abs(d[1]) if abs(d[1]) > 1e-9 else math.inf
        return min(tx, ty) + GAP

    def arr(self, a: str, b: str, tex: str = "", side: str = "left", bend: float = 0.0, color: str = "ink",
            dash: str = "solid", width: float = style.VECTOR, at: float = 0.5, shift: float = 0.0,
            offset: float = 0.0):
        """An arrow from the object a to the object b, with the name tex on the left or the right of the direction
        of the arrow. bend > 0 bends the arrow to its left, as a fraction of its length. shift moves the whole arrow
        sideways (for a parallel pair), and offset moves the name farther from the arrow."""
        p, q = self.at[a], self.at[b]
        d = (q - p) / np.linalg.norm(q - p)
        n = np.array([-d[1], d[0]])                # the left of the arrow
        p, q = p + shift * n, q + shift * n
        L = np.linalg.norm(q - p)
        ctrl = (p + q) / 2 + bend * L * n
        if bend == 0.0:
            s, t = p + self._exit(a, d) * d, q - self._exit(b, d) * d
            pts = [s, t]
            mid = s + at * (t - s)
        else:
            u0 = (ctrl - p) / np.linalg.norm(ctrl - p)
            u1 = (q - ctrl) / np.linalg.norm(q - ctrl)
            s, t = p + self._exit(a, u0) * u0, q - self._exit(b, u1) * u1
            ts = np.linspace(0.0, 1.0, 40)
            pts = [(1 - x) ** 2 * s + 2 * x * (1 - x) * ctrl + x ** 2 * t for x in ts]
            mid = 0.25 * s + 0.5 * ctrl + 0.25 * t
        self.c.path(pts, color=color, width=width, dash=dash, arrow="->", smooth=bend != 0.0)
        if tex:
            sgn = 1.0 if side == "left" else -1.0
            ang = math.degrees(math.atan2(sgn * n[1], sgn * n[0]))
            self.c.label(mid + sgn * offset * n, tex, pos=ang, color=color, size=self.label_size)

    def loop(self, a: str, tex: str = "", angle: float = 90.0, r: float = 0.22, color: str = "ink",
             width: float = style.VECTOR, dash: str = "solid"):
        """A loop at the object a that leaves it in the direction angle (degrees) and comes back."""
        p = self.at[a]
        u = np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])
        start = p + self._exit(a, u) * u
        centre = start + r * u
        a0 = math.radians(angle) + math.pi + 0.55
        a1 = a0 + 2 * math.pi - 1.1
        ts = np.linspace(a0, a1, 50)
        pts = [centre + r * np.array([math.cos(x), math.sin(x)]) for x in ts]
        self.c.path(pts, color=color, width=width, dash=dash, arrow="->", smooth=True)
        if tex:
            self.c.label(centre + r * u, tex, pos=angle, color=color, size=self.label_size)


# ---------------------------------------------------------------------------------------------- finite data
def compose(g: dict, f: dict) -> dict:
    """The composite g ∘ f of two functions given as dicts: first f, then g."""
    return {x: g[f[x]] for x in f}


def poset_morphisms(elements, leq) -> list[tuple]:
    """The morphisms of the category of a preorder: one pair (x, y) for each x <= y."""
    return [(x, y) for x, y in product(elements, repeat=2) if leq(x, y)]


class Perm(tuple):
    """A permutation of {1, ..., n} as the tuple of its values; p * q is the composite, first q and then p."""

    def __mul__(self, other):
        return Perm(self[other[i] - 1] for i in range(len(self)))

    def inv(self):
        out = [0] * len(self)
        for i, v in enumerate(self):
            out[v - 1] = i + 1
        return Perm(out)

    @staticmethod
    def identity(n: int) -> "Perm":
        return Perm(range(1, n + 1))
