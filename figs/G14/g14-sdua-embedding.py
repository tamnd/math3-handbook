"""G14, Chapter 5, fig:sdua-embedding. The degrees j with Ext^j(O_X, omega_P) not 0, for two surfaces in P^4.

The second row comes from the exact sequence 0 -> O_X -> O_{Y_1} + O_{Y_2} -> k(P) -> 0 at the common point.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, DIM = 4, 2
R = N - DIM
PLANES = {j: 2 if j == R else 0 for j in range(N + 1)}      # the number of the two sheaves O_{Y_i} with Ext^j not 0
POINT = {j: 1 if j == N else 0 for j in range(N + 1)}
# Ext^j(O_Y) -> Ext^j(O_X) -> Ext^{j+1}(k(P)) -> Ext^{j+1}(O_Y)
TWO = {j for j in range(N + 1) if PLANES[j] or (POINT.get(j + 1) and not PLANES.get(j + 1))}
assert TWO == {2, 3}
ROWS = [("cm", {R}), ("planes", TWO)]

ALT = ("Two rows. In each row a picture of a surface X in a box P^4 is on the left and the places j = 0, 1, 2, 3, 4 "
       "are on the right. For a smooth piece of a surface only j = 2 is filled. For two pieces of planes with one "
       "common point the places j = 2 and j = 3 are filled.")


@figure("g14-sdua-embedding", size=(FULL, 2.45), alt=ALT)
def embedding(c):
    u, x0, h = 1.35, 5.3, 2.5
    for k, (kind, filled) in enumerate(ROWS):
        y = -h * k
        c.region([(0, y - 1.05), (3.7, y - 1.05), (3.7, y + 1.05), (0, y + 1.05)], color="muted", k=0.95, edge="muted",
                 width=0.7)
        c.label((3.62, y - 0.98), r"\mathbb{P}^4", pos="above left", size="footnotesize", color="muted")
        if kind == "cm":
            a = np.linspace(0, 2 * np.pi, 72, endpoint=False)
            s = 1 + 0.12 * np.cos(3 * a + 0.5)
            pts = np.stack([1.75 + 1.25 * s * np.cos(a), y + 0.7 * s * np.sin(a) + 0.12 * np.cos(a)], axis=1)
            c.region(pts, color="series1", k=0.8, edge="series1", width=0.8)
            c.label((1.75, y), "X", pos="center", size="small", color="series1")
        else:
            p = (1.75, y)
            c.region([p, (1.2, y + 0.65), (0.3, y + 0.5), (0.65, y - 0.5)], color="series1", k=0.8, edge="series1",
                     width=0.8)
            c.region([p, (2.25, y + 0.75), (3.35, y + 0.45), (2.85, y - 0.55)], color="series1", k=0.8, edge="series1",
                     width=0.8)
            c.point(p, color="ink", r=2.0)
            c.label((0.95, y + 0.1), "X", pos="center", size="small", color="series1")
        c.segment((x0 - 0.4, y), (x0 + N * u + 0.4, y), color="light", width=0.7)
        for j in range(N + 1):
            on = j in filled
            c.point((x0 + j * u, y), color="series2" if on else "muted", hollow=not on, r=3.0 if on else 2.2)
            c.label((x0 + j * u, y - 0.2), str(j), pos="below", size="footnotesize", color="ink" if on else "muted")
        c.label((x0 + N * u + 0.55, y - 0.2), "j", pos="below", size="footnotesize", color="muted")
        c.label((x0 + R * u, y + 0.15), "j = r", pos="above", size="footnotesize", color="series2")
