"""G9, Chapter 10, fig:exot-plumbing. Plumbing of two bands.

(a) Two bands with a square. (b) The squares are identified by (x, y) ~ (y, x). (c) The second band outside of the square is a handle. The
program checks that the exchange maps the square to itself and the line y = 0 to the line x = 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

H = 0.32                                                        # half of the width of a band
SWAP = np.array([[0, 1], [1, 0]])
corners = {(-1, -1), (-1, 1), (1, -1), (1, 1)}
assert {tuple(int(t) for t in SWAP @ np.array(p)) for p in corners} == corners
assert np.allclose(SWAP @ np.array([0.7, 0.0]), [0.0, 0.7])

ALT = ("Three panels. First two horizontal bands, one above the other, each with a dark square in the middle and a "
       "line along its centre. Then a horizontal and a vertical band that cross in a dark square. Then the "
       "horizontal band with a curved band that starts at the upper side of the square and comes back to its lower "
       "side.")


def band(ax, y, colour, name, line, L=1.45, E=1.45):
    ax.path([(-L, y - H), (E, y - H), (E, y + H), (-L, y + H)], color=None, closed=True, fill=tint(colour, 0.8))
    for s in (-1, 1):
        ax.segment((-L, y + s * H), (E, y + s * H), width=1.0)
    ax.path([(-H, y - H), (H, y - H), (H, y + H), (-H, y + H)], color="ink", width=0.7, closed=True, fill=tint(colour, 0.5))
    ax.segment((-L, y), (E, y), color=colour, width=1.3)
    if name:
        ax.label((-L, y + H), name, pos="above right", color=colour, gap=3)
        ax.label((L, y), line, pos="right", color=colour, gap=3)


@figure("g9-exot-plumbing", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def plumbing(a, b, c):
    for ax in (a, b, c):
        ax.view(-1.6, 2.1, -1.8, 1.8)
    band(a, 0.75, "series1", "E_1", "S_1")
    band(a, -0.75, "series2", "E_2", "S_2")
    band(b, 0, "series1", "", "")
    L = 1.45
    for s in (-1, 1):
        b.path([(-H, s * H), (H, s * H), (H, s * L), (-H, s * L)], color=None, closed=True, fill=tint("series2", 0.8))
        for t in (-1, 1):
            b.segment((t * H, s * H), (t * H, s * L), width=1.0)
    b.segment((0, -L), (0, L), color="series2", width=1.3)
    b.point((0, 0), color="ink", r=2.2)
    b.label((L, 0), "S_1", pos="right", color="series1", gap=3)
    b.label((0, L), "S_2", pos="above", color="series2", gap=3)
    b.label((-L, H), "E_1", pos="above right", color="series1", gap=3)
    b.label((H, -L), "E_2", pos="above right", color="series2", gap=3)

    band(c, 0, "series1", "", "", E=1.1)

    def track(d):
        """The line parallel to the core of the handle at the distance d to its left side."""
        q = np.linspace(0, math.pi / 2, 21)
        top = [(0.95 - (0.95 + d) * math.cos(t), 0.42 + (0.95 + d) * math.sin(t)) for t in q]
        end = [(0.95 + (0.75 + d) * math.cos(t), 0.42 + (0.95 + d) * math.sin(t)) for t in q[::-1]]
        half = [(-d, H), *top, *end]
        return np.array(half + [(x, -y) for x, y in half[::-1]])

    outer, core, inner = track(H), track(0), track(-H)
    c.path(np.concatenate([outer, inner[::-1]]), color=None, closed=True, fill=tint("series2", 0.8))
    c.path(outer, width=1.0)
    c.path(inner, width=1.0)
    c.path(core, color="series2", width=1.3)
    for s in (-1, 1):
        c.point((0, s * H), color="ink", r=2.2)
    c.label((-1.45, H), "E_1", pos="above right", color="series1", gap=3)
    c.label((-0.12, 1.25), r"D_+ \times D^m", pos="above left", color="series2", gap=0, size="footnotesize")
