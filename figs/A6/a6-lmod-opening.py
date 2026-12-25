"""A6, Chapter 1, fig:lmod-opening. Four modules side by side.

(a) Z/12 as a clock, with 5 acting as five steps, from 0 to 5. (b) The plane Q^2 with diag(1, 2), which maps each axis
into itself; a vector off the axes turns. (c) The columns k^2 with the matrix unit E12 of M2(k): e2 -> e1 -> 0.
(d) The quaternions on R^4 = H, with i acting by left multiplication: 1 -> i -> -1 and j -> k -> -j. The program
checks the facts it draws: 5 steps from 0 reach 5 on the clock, diag(1, 2) fixes the axes as lines, E12 e2 = e1 and
E12 e1 = 0, and the products of the quaternion units.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N, R = 12, 5
assert (0 + R) % N == 5
D = np.diag([1, 2])
assert (D @ [1, 0] == [1, 0]).all() and (D @ [0, 1] == [0, 2]).all()
W = np.array([1, 1])
assert (D @ W == [1, 2]).all()
E12 = np.array([[0, 1], [0, 0]])
assert (E12 @ [0, 1] == [1, 0]).all() and (E12 @ [1, 0] == 0).all()


def qmul(p, q):
    """The product of quaternions written as (a, b, c, d) = a + bi + cj + dk."""
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


ONE, I, J, K = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
assert qmul(I, ONE) == I and qmul(I, I) == (-1, 0, 0, 0)
assert qmul(I, J) == K and qmul(I, K) == (0, 0, -1, 0)

ALT = ("Four small panels. (a) Twelve dots on a circle numbered 0 to 11, with a curved arrow along the circle from 0 "
       "to 5 marked 5. (b) Two axes drawn thick, with the arrows e1 and 2 e2 along them, since diag(1, 2) keeps each "
       "axis, and two arrows from the origin, w to (1, 1) and Aw to (1, 2). (c) The vectors e1 and e2 with an arrow "
       "from the tip of e2 to the tip of e1 and from e1 to the origin, marked E12. (d) Two rows: 1, i, -1 joined by "
       "arrows marked i, and j, k, -j joined by arrows marked i.")


@figure("a6-lmod-opening", size=(FULL, 1.75), panels=4, share=False, ratios=(1, 1, 1, 1.15), alt=ALT)
def opening(a, b, c, d):
    a.circle((0, 0), 1.0, color="light", width=0.5)
    for k in range(N):
        t = math.pi / 2 - 2 * math.pi * k / N
        a.point((math.cos(t), math.sin(t)), str(k), pos=math.degrees(t), r=1.6, size="scriptsize")
    t0, t1 = 90 - 6, 90 - 360 * R / N + 6
    a.arc((0, 0), 0.72, t1, t0, color="accent", width=1.0, arrow="<-")
    a.label((0.3, 0.2), "5", pos="center", color="accent")
    a.caption = r"$\mathbb{Z}$ on $\mathbb{Z}/12$"

    b.segment((-0.3, 0), (1.6, 0), color="accent", width=1.0)
    b.segment((0, -0.3), (0, 2.3), color="accent", width=1.0)
    b.arrow((0, 0), (1, 0), color="ink", width=0.9, label="e_1", pos="below")
    b.arrow((0, 0), (0, 2), color="ink", width=0.9, label="2e_2", pos="left")
    b.arrow((0, 0), tuple(W), color="muted", width=0.7, label="w", pos="right")
    b.arrow((0, 0), tuple(D @ W), color="ink", width=0.9, label="Aw", pos="right")
    b.caption = r"$\mathbb{Q}[x]$ on $\mathbb{Q}^2$"

    c.segment((-0.3, 0), (1.5, 0), color="muted", width=0.4)
    c.segment((0, -0.3), (0, 1.5), color="muted", width=0.4)
    c.arrow((0, 0), (1, 0), color="ink", width=0.9, label="e_1", pos="above left")
    c.arrow((0, 0), (0, 1), color="ink", width=0.9, label="e_2", pos="left")
    c.path([(0.08, 1.0), (0.75, 0.75), (1.0, 0.1)], smooth=True, color="accent", width=0.8, arrow="->")
    c.path([(0.95, -0.1), (0.5, -0.3), (0.08, -0.08)], smooth=True, color="accent", width=0.8, arrow="->")
    c.label((1.02, 0.75), "E_{12}", pos="right", color="accent", size="footnotesize")
    c.caption = r"$M_2(k)$ on $k^2$"

    rows = [["1", "i", "-1"], ["j", "k", "-j"]]
    for r, row in enumerate(rows):
        y = -0.9 * r
        for k, n in enumerate(row):
            d.label((1.1 * k, y), n, pos="center")
        for k in range(2):
            d.arrow((1.1 * k + 0.22, y), (1.1 * k + 0.85, y), color="accent", width=0.8, label="i", pos="above",
                    at=0.5)
    d.caption = r"$\mathbb{H}$ on $\mathbb{R}^4$"
