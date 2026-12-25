"""N10, Chapter 3, fig:stm-cones. Invariant cones of A = diag(1/2, 2) and its perturbations, in the maximum norm.

The twelve matrices A + E have perturbations E with the max-norm operator norm (the largest row sum of |E_ij|)
equal to 0.2, drawn from a fixed seed. The program checks that each A + E maps the unstable cone C^u = {|x| <= |y|}
into C^u_{0.39}, the bound (lambda + delta)/mu = 0.7/1.8 of prop:stm-cone-invariant, and that each inverse maps the
stable cone C^s = {|y| <= |x|} into C^s_{0.45}, the bound 1/(2 |v_s|) + delta/2 with |v_s| >= 2/(1 + 2 delta). Both
are checked on 2001 directions of each cone. A linear map sends a cone spanned by two rays onto the cone spanned by
their images, so each image is drawn as the triangle on the images of the two edges of the cone.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.diag([0.5, 2.0])
DELTA = 0.2
rng = np.random.default_rng(7)
MS = []
for _ in range(12):
    E = rng.uniform(-1, 1, (2, 2))
    E *= DELTA / np.abs(E).sum(axis=1).max()
    assert abs(np.abs(E).sum(axis=1).max() - DELTA) < 1e-12
    MS.append(A + E)

GU, GS = 0.39, 0.45
assert abs((0.5 + DELTA) / (2 - DELTA) - 0.3889) < 1e-4 and GU >= (0.5 + DELTA) / (2 - DELTA)
assert GS >= 1 / (2 * 2 / (1 + 2 * DELTA)) + DELTA / 2 - 1e-12
T = np.linspace(-1, 1, 2001)
WU = WS = 0.0
for M in MS:
    V = M @ np.stack([T, np.ones_like(T)])
    WU = max(WU, float(np.max(np.abs(V[0] / V[1]))))
    V = np.linalg.solve(M, np.stack([np.ones_like(T), T]))
    WS = max(WS, float(np.max(np.abs(V[1] / V[0]))))
assert WU <= GU and WS <= GS
assert WU > 0.25 and WS > 0.25


def tri(p, q):
    """The two triangles of a double cone with the edge rays through p and q (at the end of the window)."""
    return [[(0, 0), tuple(p), tuple(q)], [(0, 0), tuple(-p), tuple(-q)]]


ALT = ("Two square panels centred at the origin. Left: a light bow tie around the vertical axis between the two "
       "diagonals, the unstable cone, and inside it darker narrow bow ties, the images under twelve matrices, all "
       "inside dashed lines of slope about 2.6; thin lines mark the edges of the images. The square is the unit "
       "ball of the maximum norm. Right: the same picture turned a quarter turn, for the stable cone "
       "around the horizontal axis and the inverse matrices.")


@figure("n10-stm-cones", size=(FULL, 2.4), panels=2, alt=ALT)
def cones(a, b):
    for c, cap in ((a, r"$C^u$ and its images under $A + E$"), (b, r"$C^s$ and its images under $(A + E)^{-1}$")):
        c.view(-1.25, 1.25, -1.25, 1.25)
        c.axes(-1.1, 1.1, -1.1, 1.1, xticks=[], yticks=[], zero="", over=0.08)
        c.caption = cap
    for t in tri(np.array([-1.0, 1.0]), np.array([1.0, 1.0])):
        a.region(t, color="accent", k=style.REGION)
    for M in MS:
        p, q = M @ np.array([-1.0, 1.0]), M @ np.array([1.0, 1.0])
        for t in tri(p / p[1], q / q[1]):
            a.region(t, color="accent", k=style.REGION_STRONG)
        for r in (p / p[1], q / q[1]):
            a.segment(tuple(-r), tuple(r), color="accent", width=style.CONSTR)
    for s in (1, -1):
        a.segment((-s * GU, -1), (s * GU, 1), color="ink", dash="dashed")
    for t in tri(np.array([1.0, -1.0]), np.array([1.0, 1.0])):
        b.region(t, color="accent", k=style.REGION)
    for M in MS:
        p, q = np.linalg.solve(M, [1.0, -1.0]), np.linalg.solve(M, [1.0, 1.0])
        for t in tri(p / p[0], q / q[0]):
            b.region(t, color="accent", k=style.REGION_STRONG)
        for r in (p / p[0], q / q[0]):
            b.segment(tuple(-r), tuple(r), color="accent", width=style.CONSTR)
    for s in (1, -1):
        b.segment((-1, -s * GS), (1, s * GS), color="ink", dash="dashed")
    a.label((0.39, 1.0), r"C^u_{0.39}", pos="right")
    b.label((1.0, 0.45), r"C^s_{0.45}", pos="above")
