"""G12, Chapter 6, fig:sutw-wigner.

The entries of the rows 0 and 2 of the matrix of the turn by beta on the space of dimension 5.

The program computes the matrix from the finite sum, checks that it is orthogonal and agrees with exp(beta (F - E)/2),
and that the middle entry is the Legendre polynomial of degree 2 of cos beta.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 4


def matrix(be):
    a, b, f = math.cos(be / 2), -math.sin(be / 2), math.factorial
    d = np.zeros((M + 1, M + 1))
    for j in range(M + 1):
        for k in range(M + 1):
            for s in range(max(0, j - k), min(j, M - k) + 1):
                d[j, k] += (a ** (M - k + j - 2 * s) * (-b) ** s * b ** (k - j + s)
                            / (f(M - k - s) * f(s) * f(j - s) * f(k - j + s)))
            d[j, k] *= math.sqrt(f(M - j) * f(j) * f(M - k) * f(k))
    return d


B = np.linspace(0, math.pi, 121)
D = np.array([matrix(b) for b in B])
G = np.zeros((M + 1, M + 1))                       # F - E in the basis p_j
for j in range(M):
    G[j + 1, j] = math.sqrt((j + 1) * (M - j))
    G[j, j + 1] = -G[j + 1, j]
for b, d in zip(B[::20], D[::20]):
    x = b / 2 * G / 2**10
    e = np.eye(M + 1) + x + x @ x / 2 + x @ x @ x / 6
    for _ in range(10):
        e = e @ e
    assert np.allclose(d @ d.T, np.eye(M + 1)) and np.abs(d - e).max() < 1e-6
assert np.allclose(D[:, 2, 2], (3 * np.cos(B) ** 2 - 1) / 2) and abs(D[60, 2, 2] + 0.5) < 1e-12
assert np.allclose(D[:, 2, 0], D[:, 2, 4])
ALT = ("Two graphs over the interval from 0 to 180 degrees. Left: a falling curve, a rising curve and three waves "
       "with one top or bottom. Right: the middle entry falls from 1 to -1/2 at 90 degrees and rises to 1, with two "
       "smaller waves that cross 0 at 90 degrees and one arch with its top at 90 degrees.")


@figure("g12-sutw-wigner", size=(FULL, 2.7), panels=2, aspect="auto", share=False, alt=ALT)
def picture(l, r):
    where = {l: [(16, "0", "above right"), (36, "1", "below left"), (60, "2", "above"), (84, "3", "below right"),
                 (104, "4", "above left")],
             r: [(60, "0, 4", "above"), (30, "1", "above"), (110, "2", "left"), (30, "3", "below"), None]}
    for c, j in ((l, 0), (r, 2)):
        c.axes(0, 180, -1, 1, xlabel="", ylabel="", xticks=[90, 180], xticklabels=["", ""],
               yticks=[-1, -0.5, 0.5, 1], yticklabels=["-1", r"-\frac12", r"\frac12", "1"], over=0.16)
        c.path([(180, 0), (196, 0)], color="ink", width=0.5, arrow="->", layer=1.5)
        c.label((193, 0), r"\beta", pos="above", gap=3, size="footnotesize")
        for k in range(M + 1):
            main = j == 2 and k == 2
            c.curve(np.stack([np.degrees(B), D[:, j, k]], axis=1), color="accent" if main or (j == 0 and k < 3) else "ink",
                    width=1.4 if main else 0.9, dash="dashed" if k > 2 else "solid")
            if where[c][k]:
                i, name, pos = where[c][k]
                c.label((float(np.degrees(B[i])), float(D[i, j, k])), f"k = {name}", pos=pos, gap=2.5, size="footnotesize")
        c.label((180, 0), r"180^\circ", pos="below right", gap=4, size="footnotesize")
    l.label((90, 0), r"90^\circ", pos="below", gap=4, size="footnotesize")
    r.point((90, -0.5), r=2.2)
    r.label((90, -0.5), r"(90^\circ, -\tfrac12)", pos="below", gap=4, size="footnotesize")
    l.caption, r.caption = "$j = 0$", "$j = 2$"
