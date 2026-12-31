"""A17, Chapter 4, fig:shor-region. The possible spectra of A + B for n = 3, alpha = (4, 1, 0) and beta = (3, 2, 0).

The decreasing lists gamma with the sum 10 are drawn by (gamma_1, gamma_3). The program builds the region from the
inequalities alone: the three forms of Lidskii's theorem, (1) gamma - alpha < beta, (2) gamma - beta < alpha and
(3) alpha + beta^up < gamma, each for all k and all sets J of k indices, together with gamma_1 >= gamma_2 >= gamma_3.
It finds the corners as the feasible intersections of two boundary lines and orders them around their mean. For
each edge it records which forms are tight on the whole edge. Then it draws 3000 random sums diag(alpha) +
U diag(beta) U^* with U from the Haar measure. The method: the program checks the six corners (4, 3, 3), (4, 4, 2),
(6, 4, 0), (7, 3, 0), (7, 2, 1) and (6, 2, 2), that each random spectrum satisfies all inequalities, and that each
corner has a random spectrum within 0.6 of it. Chapter 10 proves that the region is exactly the set of spectra.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

AL = np.array([4.0, 1.0, 0.0])
BE = np.array([3.0, 2.0, 0.0])
TOT = AL.sum() + BE.sum()
rng = np.random.default_rng(7)

INEQ = []   # (a, b, form): a . gamma <= b
for k in (1, 2):
    for J in itertools.combinations(range(3), k):
        a = np.zeros(3)
        a[list(J)] = 1
        INEQ.append((a, a @ AL + BE[:k].sum(), 1))
        INEQ.append((a, a @ BE + AL[:k].sum(), 2))
        b = np.zeros(3)
        b[:k] = 1
        INEQ.append((-b, -(AL + BE[::-1])[list(J)].sum(), 3))
INEQ.append((np.array([-1.0, 1.0, 0.0]), 0.0, 0))
INEQ.append((np.array([0.0, -1.0, 1.0]), 0.0, 0))


def feasible(g, tol=1e-9):
    return all(a @ g <= b + tol for a, b, _ in INEQ)


VERTS = set()
for (a1, b1, _), (a2, b2, _) in itertools.combinations(INEQ, 2):
    M = np.array([a1, a2, np.ones(3)])
    if abs(np.linalg.det(M)) < 1e-9:
        continue
    g = np.linalg.solve(M, [b1, b2, TOT])
    if feasible(g):
        VERTS.add(tuple(np.round(g, 9) + 0.0))
VERTS = [np.array(v) for v in VERTS]
MEAN = np.mean(VERTS, axis=0)
VERTS.sort(key=lambda g: np.arctan2(g[2] - MEAN[2], g[0] - MEAN[0]))
assert sorted(tuple(v) for v in VERTS) == sorted([(4, 3, 3), (4, 4, 2), (6, 4, 0), (7, 3, 0), (7, 2, 1), (6, 2, 2)])


def tight(g):
    return {f for a, b, f in INEQ if abs(a @ g - b) < 1e-9}


EDGES = []
for i in range(len(VERTS)):
    p, q = VERTS[i], VERTS[(i + 1) % len(VERTS)]
    forms = tight(p) & tight(q)
    assert forms, (p, q)
    EDGES.append((p, q, sorted(forms)))


def haar(n):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    qq, r = np.linalg.qr(z)
    return qq * (np.diag(r) / abs(np.diag(r)))


SPEC = []
for _ in range(3000):
    U = haar(3)
    g = np.linalg.eigvalsh(np.diag(AL) + U @ np.diag(BE) @ U.conj().T)[::-1]
    assert feasible(g, 1e-8) and np.isclose(g.sum(), TOT)
    SPEC.append(g)
SPEC = np.array(SPEC)
for v in VERTS:
    assert np.min(np.linalg.norm(SPEC - v, axis=1)) < 0.6, v


def xy(g):
    return (float(g[0]), float(g[2]))


ALT = ("A graph with gamma_1 from 4 to 7 on the horizontal axis and gamma_3 from 0 to 3 on the vertical axis. A shaded "
       "hexagon has the corners (4, 3), (4, 2), (6, 0), (7, 0), (7, 1) and (6, 2), in the coordinates gamma_1 and "
       "gamma_3. Each edge carries the numbers of the forms of Lidskii's theorem that give it, and the edge from (4, 3) "
       "to (6, 2), where gamma_2 = gamma_3, is dashed. Many small dots, the spectra of random sums, fill the hexagon.")


@figure("a17-shor-region", size=(FULL, 2.6), aspect="auto", alt=ALT)
def region(cv):
    # the horizontal axis is below 0, so that the label of the bottom edge does not look like a tick label
    cv.axes(3.4, 7.6, -0.6, 3.4, xlabel=r"\gamma_1", ylabel=r"\gamma_3", xticks=[4, 5, 6, 7], yticks=[0, 1, 2, 3],
            origin=(3.4, -0.6))
    cv.region([xy(v) for v in VERTS], color="accent", k=0.9)
    cv.scatter([xy(g) for g in SPEC], color="accent", r=0.6)
    for p, q, forms in EDGES:
        cv.segment(xy(p), xy(q), color="ink", dash="dashed" if forms == [0] else "solid")
        mid = ((p[0] + q[0]) / 2, (p[2] + q[2]) / 2)
        # the outer normal of the edge on the page, where a unit of gamma_1 is about twice as long as one of gamma_3
        t = np.array([2.0 * (q[0] - p[0]), q[2] - p[2]])
        out = np.array([t[1], -t[0]])
        out = out if out @ [2.0 * (mid[0] - MEAN[0]), mid[1] - MEAN[2]] > 0 else -out
        lab = ", ".join(str(f) for f in forms if f) or r"\gamma_2 = \gamma_3"
        cv.label(mid, lab, pos=float(np.degrees(np.arctan2(out[1], out[0]))), gap=5, size="footnotesize")
    for v in VERTS:
        cv.point(xy(v), color="ink", r=1.4)
