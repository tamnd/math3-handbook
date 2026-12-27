"""Helpers for the pictures of modules and comodules in F14, Chapter 9.

The strand of a module goes straight down at the place x. A strand of the algebra that ends on it at a dot is an
action, and a strand that leaves it at a dot is a coaction. Both are quarter ellipses, vertical at the free end.
`flip` draws the flip of vector spaces, a crossing without a strand in front.
"""

from __future__ import annotations

import numpy as np

from _hopf14 import dot
from _strings14 import down, strand


def act(c, x: float, y: float, x0: float, y0: float, **kw):
    """An action: a strand from (x0, y0) above ends at the dot (x, y) on the strand of the module."""
    a = np.linspace(0.0, np.pi / 2, 30)
    strand(c, [np.array([x0 + (x - x0) * (1 - np.cos(t)), y0 + (y - y0) * np.sin(t)]) for t in a], **kw)
    dot(c, (x, y))


def coact(c, x: float, y: float, x1: float, y1: float, **kw):
    """A coaction: a strand leaves the dot (x, y) on the strand of the comodule and goes to (x1, y1) below."""
    a = np.linspace(0.0, np.pi / 2, 30)
    strand(c, [np.array([x + (x1 - x) * np.sin(t), y + (y1 - y) * (1 - np.cos(t))]) for t in a], **kw)
    dot(c, (x, y))


def flip(c, x0: float, x1: float, top: float, bottom: float, **kw):
    """The strands at the places x0 and x1 change their places between two heights."""
    strand(c, down([(x0, top), (x1, bottom)]), **kw)
    strand(c, down([(x1, top), (x0, bottom)]), **kw)
