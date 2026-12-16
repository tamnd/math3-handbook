"""N5, Chapter 10, fig:rmt-koebe-iteration.

Koebe's iteration (alg:rmt-koebe) for the square Q = {|Re z| < 1/2, |Im z| < 1/2}. Each step takes the boundary
point c nearest to 0, maps by phi_c, takes the square root whose image contains w = sqrt(-c) and maps by phi_w.
Panel (a): the boundary of Q and of its images after 1 and 2 steps. Panel (b): the images after 5, 20 and 40 steps,
with the unit circle dashed. The distance r_n from 0 to the boundary is 0.5, 0.510, 0.533 after 0, 1, 2 steps and
0.645, 0.802, 0.878 after 5, 20, 40 steps. The derivative |F_n'(0)| after 40 steps is 1.667, and the Riemann map has
|f'(0)| = 1.854.

The method: the program samples the boundary with 40000 points, does the steps with a continuous argument along the
boundary for the square root and chooses the sign by the winding number about w. It checks the distances and the
derivative against the values above.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 40000
T = np.arange(N) / N
U = 4 * T
I = np.floor(U).astype(int)
CORNERS = np.array([0.5 - 0.5j, 0.5 + 0.5j, -0.5 + 0.5j, -0.5 - 0.5j])
B0 = CORNERS[I % 4] + (U - I) * (CORNERS[(I + 1) % 4] - CORNERS[I % 4])


def step(b):
    j = int(np.argmin(abs(b)))
    c = b[j]
    z = np.roll((b - c) / (1 - np.conj(c) * b), -j)
    th = np.empty(N)
    th[0] = 0
    th[1] = np.angle(z[1])
    th[2:] = th[1] + np.cumsum(np.angle(z[2:] / z[1:-1]))
    s = np.sqrt(abs(z)) * np.exp(0.5j * th)
    s[0] = 0
    w = np.sqrt(-c + 0j)
    if abs(np.sum(np.angle((np.roll(s, -1) - w) / (s - w)))) < math.pi:
        s = -s
    return np.roll((s - w) / (1 - np.conj(w) * s), j), (1 + abs(c)) / (2 * w)


STAGES = {0: B0}
b, d = B0, 1
for n in range(1, 41):
    b, fac = step(b)
    d *= fac
    if n in (1, 2, 5, 20, 40):
        STAGES[n] = b
WANT = {0: 0.5, 1: 0.510, 2: 0.533, 5: 0.645, 20: 0.802, 40: 0.878}
for n, r in WANT.items():
    assert abs(min(abs(STAGES[n])) - r) < 1e-3
assert abs(abs(d) - 1.667) < 1e-3
assert all(np.max(abs(np.diff(s))) < 0.01 for s in STAGES.values())
ALT = ("Two panels. On the left, a square about the origin, a slightly larger curve close to the square, and a "
       "turned shape with four points and curved sides. On the right, three closed curves with scalloped edges that "
       "come closer and closer to a dashed unit circle.")


def pts(s):
    s = np.append(s[::10], s[0])
    return [(z.real, z.imag) for z in s]


@figure("n5-rmt-koebe-iteration", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def koebe_iteration(a, b):
    for p, ns in ((a, (0, 1, 2)), (b, (5, 20, 40))):
        p.view(-1.12, 1.12, -1.12, 1.12)
        p.circle((0, 0), 1, color="muted", width=0.5, dash="dashed")
        for k, n in enumerate(ns):
            p.curve(pts(STAGES[n]), color=f"series{k + 1}", width=0.7)
        p.point((0, 0), color="ink", r=1.2)
    a.caption = "The square and the steps $1$ and $2$"
    b.caption = "The steps $5$, $20$ and $40$"
