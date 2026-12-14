"""A1, Chapter 10, fig:loss-of-orthogonality. How far the computed Q is from orthogonal, for three QR methods.

The method: for the Hilbert matrix H_n (entries 1/(i + j - 1)) with n = 2, ..., 12 the program computes Q by
classical Gram-Schmidt, by modified Gram-Schmidt (both written out here as in examples/A1/qr) and by Householder
reflections (numpy.linalg.qr, which calls LAPACK), and plots the loss of orthogonality |Q^T Q - I| in the Frobenius
norm on a scale of powers of 10. It checks the claims of the text: at n = 10 classical Gram-Schmidt has lost all
orthogonality (loss > 1), modified Gram-Schmidt keeps a few digits (loss between 1e-6 and 1e-2), and Householder
stays near the rounding unit (loss < 1e-14) for every n.
"""

import math

import numpy as np

from mhb.figlib import figure, style

NS = list(range(2, 13))


def hilbert(n):
    i = np.arange(1, n + 1)
    return 1.0 / (i[:, None] + i[None, :] - 1)


def gram_schmidt(a, modified):
    m, n = a.shape
    q = np.zeros((m, n))
    for j in range(n):
        v = a[:, j].copy()
        for i in range(j):
            r = float(np.sum(q[:, i] * (v if modified else a[:, j])))
            v = v - r * q[:, i]
        q[:, j] = v / math.sqrt(float(np.sum(v * v)))
    return q


def loss(q):
    n = q.shape[1]
    return float(np.linalg.norm(q.T @ q - np.eye(n)))


DATA = {"cgs": [], "mgs": [], "hh": []}
for n in NS:
    h = hilbert(n)
    DATA["cgs"].append(loss(gram_schmidt(h, False)))
    DATA["mgs"].append(loss(gram_schmidt(h, True)))
    DATA["hh"].append(loss(np.linalg.qr(h)[0]))
k10 = NS.index(10)
assert DATA["cgs"][k10] > 1 and 1e-6 < DATA["mgs"][k10] < 1e-2
assert max(DATA["hh"]) < 1e-14
assert all(m <= c * 1.01 for m, c in zip(DATA["mgs"], DATA["cgs"], strict=True))
ALT = ("A plot on a scale of powers of 10 of the loss of orthogonality against the size n of the Hilbert matrix, from "
       "2 to 12. Classical Gram-Schmidt climbs fastest and reaches about 1 at n = 7. Modified Gram-Schmidt climbs more "
       "slowly. Householder stays flat near 10 to the power -15.")


@figure("a1-loss-of-orthogonality", size=(4.6, 2.5), aspect="auto", alt=ALT)
def loss_plot(c):
    c.axes(2, 12.3, -17, 2, xlabel="n", ylabel="", xticks=list(range(2, 13, 2)), yticks=list(range(-16, 2, 4)),
           yticklabels=[rf"$10^{{{k}}}$" if k else "1" for k in range(-16, 2, 4)], grid=True, origin=(2, -17),
           zero="")
    c.text((2, 2.9), r"$\lVert Q^{\mathsf T} Q - I \rVert$", pos="right", size="footnotesize")
    series = (("cgs", "accent", "classical"), ("mgs", "ink", "modified"), ("hh", "muted", "Householder"))
    for key, color, words in series:
        pts = [(n, math.log10(max(v, 1e-17))) for n, v in zip(NS, DATA[key], strict=True)]
        c.polyline(pts, color=color, width=style.CURVE if color == "accent" else style.VECTOR)
        for p in pts:
            c.point(p, color=color, r=1.5)
        c.text((pts[-1][0] + 0.2, pts[-1][1]), words, pos="right", color=color, size="footnotesize")
