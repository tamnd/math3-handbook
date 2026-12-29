"""Helpers for the figures of F10, Chapter 2: open intervals of the line, small posets and their sieves, and arrows
between labels.

An open interval (a, b) is drawn as a thick segment with a hollow dot at each end, and its name above it. A finite
union of open intervals is a sorted list of pairs; `union` merges such a list, and `covers` tests that a family of
intervals has the given interval as its union. A sieve on an element p of a poset is a down-set of the elements below
p; `down_closure` and `pullback` compute with them. `Diagram` puts labels at places of the plane and draws arrows from
the edge of one label to the edge of another, as the helper of the same name for the figures of F6.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import style

TEXT = 0.075        # the half width of one character of a label, in units of the drawing
HALF_H = 0.17       # the half height of a label, in units of the drawing
GAP = 0.06          # the space between the end of an arrow and the edge of a label


# ---------------------------------------------------------------------------------------------- intervals
def union(intervals):
    """The union of open intervals as a sorted list of disjoint open intervals. Two intervals that only touch at an
    end stay apart, since the common end is in neither."""
    out = []
    for a, b in sorted(i for i in intervals if i[0] < i[1]):
        if out and a < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def meet(i, j):
    """The intersection of two open intervals, or None when it is empty."""
    a, b = max(i[0], j[0]), min(i[1], j[1])
    return (a, b) if a < b else None


def covers(family, whole) -> bool:
    """True when the open intervals of the family lie in `whole` and have it as their union."""
    return all(whole[0] <= a and b <= whole[1] for a, b in family) and union(family) == [tuple(whole)]


def bar(c, a, b, y, name="", color="accent", pos="above", size="footnotesize", ends=True):
    """The open interval (a, b) at height y: a thick segment with hollow dots at the ends, and its name."""
    c.segment((a, y), (b, y), color=color, width=style.CURVE)
    if ends:
        for x in (a, b):
            c.point((x, y), color=color, hollow=True, r=1.6)
    if name:
        c.label(((a + b) / 2, y), name, pos=pos, color=color, size=size, gap=3.0)


# ---------------------------------------------------------------------------------------------- posets
def down_closure(gens, leq, elements):
    """The down-set of the elements below some generator."""
    return frozenset(x for x in elements if any(leq(x, g) for g in gens))


def is_sieve(S, p, leq, elements) -> bool:
    """A sieve on p in a poset: a set of elements below p that contains each element below one of its members."""
    return all(leq(x, p) for x in S) and all(y in S for x in S for y in elements if leq(y, x))


def pullback(S, q, leq):
    """The pullback of a sieve S on p along q <= p: the members of S below q."""
    return frozenset(x for x in S if leq(x, q))


# ---------------------------------------------------------------------------------------------- diagrams
def _visible(tex: str) -> int:
    """The number of characters that a label shows, from its TeX: a command counts as one character."""
    import re
    s = re.sub(r"\\(mathsf|mathrm|mathcal|mathbb|operatorname|text|bar|overline)\b", "", tex)
    s = re.sub(r"\\[a-zA-Z]+", "x", s)
    s = re.sub(r"[{}_^\\ ]", "", s)
    return max(len(s), 1)


class Diagram:
    """Labels at places of the plane, with arrows between them. obj(key, p, tex) adds a label; arr(a, b) an arrow."""

    def __init__(self, c, size: str = "small", label_size: str = "footnotesize"):
        self.c = c
        self.size = size
        self.label_size = label_size
        self.at: dict[str, np.ndarray] = {}
        self.half: dict[str, tuple[float, float]] = {}

    def obj(self, key: str, p, tex: str | None = None, color: str = "ink", half=None):
        """A label at p, its TeX the key by default. half = (w, h) gives the half size of its box by hand."""
        p = np.asarray(p, dtype=float)
        self.at[key] = p
        tex = key if tex is None else tex
        if tex:
            self.c.label(p, tex, pos="center", color=color, size=self.size)
        self.half[key] = half or (0.05 + TEXT * _visible(tex), HALF_H)
        return p

    def _exit(self, key: str, d: np.ndarray) -> float:
        hw, hh = self.half[key]
        tx = hw / abs(d[0]) if abs(d[0]) > 1e-9 else math.inf
        ty = hh / abs(d[1]) if abs(d[1]) > 1e-9 else math.inf
        return min(tx, ty) + GAP

    def arr(self, a: str, b: str, tex: str = "", side: str = "left", color: str = "ink", dash: str = "solid",
            width: float = style.VECTOR, at: float = 0.5, head: bool = True):
        """An arrow (or with head=False a plain line) from the label a to the label b, with the name tex on the
        left or the right of its direction."""
        p, q = self.at[a], self.at[b]
        d = (q - p) / np.linalg.norm(q - p)
        n = np.array([-d[1], d[0]])
        s, t = p + self._exit(a, d) * d, q - self._exit(b, d) * d
        self.c.path([s, t], color=color, width=width, dash=dash, arrow="->" if head else "")
        if tex:
            sgn = 1.0 if side == "left" else -1.0
            ang = math.degrees(math.atan2(sgn * n[1], sgn * n[0]))
            self.c.label(s + at * (t - s), tex, pos=ang, color=color, size=self.label_size)
