"""A17, Chapter 6, fig:pert-matching. The groups of discs in the proof of the bound for the matching distance.

A is block diagonal with a 3 x 3 nilpotent Jordan block J and diag(1.1, 1.1 + 0.6i). B = A + E, where E has the entry
1e-3 in the place (3, 1). The method: the program computes the eigenvalues of A and B with numpy, the norms, the radius
r = (2M)^(1 - 1/n) ||A - B||^(1/n) of the proof, the groups of discs (chains of discs that meet), and the best matching
by a search over all 120 permutations. It checks the numbers of the example in the text (||A|| = 1.253, r = 0.524,
d = 0.1), that each eigenvalue of B lies in a disc, that each group holds as many eigenvalues of B as of A, and the bound
d <= (2n - 1) r.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure, tint

n = 5
A = np.zeros((n, n), dtype=complex)
A[0, 1] = A[1, 2] = 1.0
A[3, 3], A[4, 4] = 1.1, 1.1 + 0.6j
E = np.zeros((n, n), dtype=complex)
E[2, 0] = 1e-3
B = A + E
ALPHA = np.array([0, 0, 0, 1.1, 1.1 + 0.6j])
assert np.allclose(np.sort_complex(np.linalg.eigvals(A)), np.sort_complex(ALPHA), atol=1e-12)
w = np.exp(2j * np.pi / 3)
BETA = np.array([0.1, 0.1 * w, 0.1 * w * w, 1.1, 1.1 + 0.6j])
assert np.allclose(np.poly(B), np.poly(BETA), atol=1e-12)
nA, nB, nD = (np.linalg.norm(X, 2) for X in (A, B, A - B))
assert abs(nA - 1.253) < 5e-4 and abs(nB - nA) < 1e-12 and abs(nD - 1e-3) < 1e-15
M = max(nA, nB)
r = (2 * M) ** (1 - 1 / n) * nD ** (1 / n)
assert abs(r - 0.524) < 5e-4 and 2 * r < 1.1 and 2 * r > 0.6


def groups(c, r):
    """The groups of indices: i and j are in one group when a chain of discs that meet joins them."""
    lab = list(range(len(c)))
    for i, j in itertools.combinations(range(len(c)), 2):
        if abs(c[i] - c[j]) <= 2 * r:
            a, b = lab[i], lab[j]
            lab = [a if x == b else x for x in lab]
    return [[i for i in range(len(c)) if lab[i] == g] for g in sorted(set(lab))]


GROUPS = groups(ALPHA, r)
assert [len(g) for g in GROUPS] == [3, 2]
for g in GROUPS:
    inside = [b for b in BETA if min(abs(b - ALPHA[i]) for i in g) <= r]
    assert len(inside) == len(g)
best = min(itertools.permutations(range(n)), key=lambda p: max(abs(ALPHA[i] - BETA[p[i]]) for i in range(n)))
D = max(abs(ALPHA[i] - BETA[best[i]]) for i in range(n))
assert abs(D - 0.1) < 1e-12 and D <= (2 * n - 1) * r

ALT = ("Five shaded discs of equal radius in the complex plane. Three discs coincide around the origin, and two "
       "discs that overlap sit around 1.1 and 1.1 plus 0.6 i. Black dots mark the centers. Three colored rings near "
       "the origin form a small triangle, each joined to the origin by a short segment, and two colored rings sit "
       "around the other two centers.")


@figure("a17-pert-matching", size=(FULL, 2.6), alt=ALT)
def matching(cv):
    cv.view(-0.75, 1.9, -0.65, 1.25)
    cv.line((-0.75, 0), (1.9, 0))
    cv.line((0, -0.65), (0, 1.25))
    CENTERS = (0, 1.1, 1.1 + 0.6j)
    for c in CENTERS:
        cv.circle((c.real, c.imag), r, color=tint("muted", 0.9), width=0.1, fill=tint("muted", 0.9))
    for c in CENTERS:
        cv.circle((c.real, c.imag), r, color="muted")
    a = np.radians(60)
    cv.segment((0, 0), (r * np.cos(a), r * np.sin(a)), color="muted", dash="dashed")
    cv.label((0.5 * r * np.cos(a), 0.5 * r * np.sin(a)), r"r", pos="above left", size="footnotesize")
    for i in range(n):
        b = BETA[best[i]]
        cv.segment((ALPHA[i].real, ALPHA[i].imag), (b.real, b.imag), color="series1", width=0.6)
    for b in BETA:
        cv.point((b.real, b.imag), color="series1", hollow=True, r=3.0)
    for c, name, pos in ((0, r"0", "left"), (1.1, r"1.1", "below"), (1.1 + 0.6j, r"1.1 + 0.6i", "above")):
        cv.point((c.real, c.imag), r=1.3)
        cv.label((c.real, c.imag), name, pos=pos, gap=9, size="footnotesize", halo=True)
