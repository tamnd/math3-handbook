"""A1, Chapter 10, fig:best-approximation. The projection p is the point of W nearest to b.

The method: the same W, b and p = (1, 3, 2) as fig:orthogonality-opening. The program picks another point w =
p - a1 + 0.6 a2 of W, and checks the Pythagoras identity |b - w|^2 = |b - p|^2 + |p - w|^2, so |b - w| > |b - p|.
The dashed circle in W round p through w holds the points of W at the same distance from b as w. The program checks
that distance at each of its 72 points.
"""

import math

import numpy as np
from c10kit import frame, patch, right_angle3, unit

from mhb.figlib import WIDE, figure

A1, A2 = np.array([1, 1, 0]), np.array([0, 1, 1])
B = np.array([2, 2, 3])
A = np.column_stack([A1, A2])
P = A @ np.linalg.solve(A.T @ A, A.T @ B)
assert np.allclose(P, (1, 3, 2))
Wp = P - A1 + 0.6 * A2
E, D = B - P, P - Wp
assert abs(E @ D) < 1e-12
assert abs((B - Wp) @ (B - Wp) - (E @ E + D @ D)) < 1e-12
RHO = math.sqrt(D @ D)
U1 = unit(D)
U2 = unit(np.cross(np.cross(A1, A2), U1))
CIRCLE = [P + RHO * (math.cos(t) * U1 + math.sin(t) * U2) for t in np.linspace(0, 2 * math.pi, 73)]
for q in CIRCLE:
    assert abs(np.linalg.norm(B - q) - np.linalg.norm(B - Wp)) < 1e-9
F = frame(A1, A2)
PATCH = patch(A1, A2, P * 0.75, half=(2.4, 1.8))
VIEW = (-70, 24)
ALT = ("The plane W, the point b above it and its projection p in it. A second point w of W lies on a dashed circle "
       "round p. The segments from b to p, from p to w and from b to w form a right triangle with the right angle at "
       "p, so b - w is the long side and is longer than b - p.")


@figure("a1-best-approximation", size=(WIDE, 2.6), view=VIEW, alt=ALT)
def best(c):
    c.polygon3([F(q) for q in PATCH], k=0.88, edge="muted")
    c.label(F(PATCH[1]), "W", pos="right", color="accent")
    for i in range(len(CIRCLE) - 1):
        if i % 2 == 0:
            c.segment3(F(CIRCLE[i]), F(CIRCLE[i + 1]), color="muted", width=0.5)
    c.segment3(F(P), F(B), color="accent", width=1.2)
    c.segment3(F(Wp), F(B), color="ink", width=0.8)
    c.segment3(F(P), F(Wp), color="muted", width=0.8)
    c.label(F((P + B) / 2), r"\lVert \mathbf{b} - \mathbf{p} \rVert", pos="right", color="accent",
            size="footnotesize")
    c.label(F((Wp + B) / 2), r"\lVert \mathbf{b} - \mathbf{w} \rVert", pos="left", size="footnotesize")
    right_angle3(c, F(P), F(E) - F(np.zeros(3)), F(Wp) - F(P), s=0.2)
    c.point(F(B), r"\mathbf{b}", pos="above")
    c.point(F(P), r"\mathbf{p}", pos="below right", color="accent")
    c.point(F(Wp), r"\mathbf{w}", pos="below left")
