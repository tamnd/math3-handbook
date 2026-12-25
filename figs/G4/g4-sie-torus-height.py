"""G4, Chapter 3, fig:sie-torus-height.

Two panels. (a) The upright torus ((2 + cos v) cos u, sin v, (2 + cos v) sin u), whose axis is the y-axis, with the
level curves of the height h = z at the heights -2.5, -2, -1, -0.5, 0, 0.5, 1, 2, 2.5 and its four critical points
(0, 0, 3), (0, 0, 1), (0, 0, -1) and (0, 0, -3). (b) The same level curves in the parameter square
[-pi, pi] x [-pi, pi], where h = (2 + cos v) sin u. A level curve solves sin u = c / (2 + cos v), on the two branches
u = arcsin(c / (2 + cos v)) and u = +-pi - arcsin(c / (2 + cos v)).

The program checks that the four points (u, v) = (pi/2, 0), (pi/2, pi), (-pi/2, pi), (-pi/2, 0) have zero gradient
and the values 3, 1, -1, -3, and that the gradient does not vanish elsewhere on a 200 x 200 grid.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure


def torus(u, v):
    return np.array([(2 + math.cos(v)) * math.cos(u), math.sin(v), (2 + math.cos(v)) * math.sin(u)])


def h(u, v):
    return (2 + math.cos(v)) * math.sin(u)


def grad(u, v):
    return np.array([(2 + math.cos(v)) * math.cos(u), -math.sin(v) * math.sin(u)])


CRIT = [(math.pi / 2, 0.0), (math.pi / 2, math.pi), (-math.pi / 2, math.pi), (-math.pi / 2, 0.0)]
for (u, v), c in zip(CRIT, (3, 1, -1, -3)):
    assert np.linalg.norm(grad(u, v)) < 1e-12 and abs(h(u, v) - c) < 1e-12
G = np.linspace(-math.pi, math.pi, 200, endpoint=False) + 0.0123
for u in G:
    for v in G:
        assert np.linalg.norm(grad(u, v)) > 1e-3

LEVELS = [-2.5, -2, -1, -0.5, 0, 0.5, 1, 2, 2.5]
VS = np.linspace(-math.pi, math.pi, 97)


def branches(c):
    """The pieces of the level curve h = c in the (u, v) square."""
    out = []
    for b in range(2):
        run = []
        for v in VS:
            s = c / (2 + math.cos(v))
            if abs(s) <= 1:
                a = math.asin(s)
                u = a if b == 0 else (math.pi - a if a >= 0 else -math.pi - a)
                run.append((u, v))
            elif run:
                out.append(run)
                run = []
        if run:
            out.append(run)
    return [r for r in out if len(r) > 1]


for c in LEVELS:
    for r in branches(c):
        for u, v in r:
            assert abs(h(u, v) - c) < 1e-9

S = grid(torus, -math.pi, math.pi, -math.pi, math.pi, 40, 20)
ALT = ("Two panels. On the left, a torus standing upright like a ring seen almost face on, with horizontal level "
       "curves drawn on it and four dots on the vertical axis: at the top and the bottom of the ring, and at the top "
       "and the bottom of the hole. On the right, a square of parameters with the same level curves; two of them, "
       "drawn thicker, close up into lens shapes, each with one tip at a dot on the top edge and the other tip on "
       "the bottom edge.")


@figure("g4-sie-torus-height", size=(FULL, 2.6), panels=2, view=(-72, 12), share=False, alt=ALT)
def torus_height(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, opacity=0.9)
    for c in LEVELS:
        col, w = ("series1", 1.0) if abs(abs(c) - 1) < 1e-9 else ("series1", 0.5)
        for r in branches(c):
            s.curve([torus(u, v) for u, v in r], color=col, width=w, bias=0.25)
    for u, v in CRIT:
        s.dot(torus(u, v), r=0.09, bias=5.0)
    s.draw()
    b.view(-math.pi, math.pi, -math.pi, math.pi)
    b.path([(-math.pi, -math.pi), (math.pi, -math.pi), (math.pi, math.pi), (-math.pi, math.pi)], color="muted",
           width=0.5, closed=True)
    for c in LEVELS:
        w = 1.0 if abs(abs(c) - 1) < 1e-9 else 0.5
        for r in branches(c):
            b.path(r, color="series1", width=w)
    for (u, v), c in zip(CRIT, (3, 1, -1, -3)):
        b.point((u, v), label=str(c), pos="above", size="footnotesize")
    b.label((math.pi, -math.pi), "u", pos="below", size="footnotesize")
    b.label((-math.pi, math.pi), "v", pos="left", size="footnotesize")
