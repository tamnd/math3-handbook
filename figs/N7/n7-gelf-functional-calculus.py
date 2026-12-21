"""N7, Chapter 11, fig:gelf-functional-calculus. The square root of a positive matrix by the functional calculus.

T = [[5, 2], [2, 2]] has the eigenvalues 6 and 1, with the unit eigenvectors (2, 1)/sqrt(5) and (1, -2)/sqrt(5).
Left: the graph of sqrt(t) with sigma(T) = {1, 6} on the axis and the values 1 and sqrt(6) above it. Right: the unit
circle and its images under T and under sqrt(T), two ellipses whose axes lie along the eigenvectors, with the semi-axes
6 and 1 for T and sqrt(6) and 1 for sqrt(T). The program checks the eigen-decomposition, that the matrix of the text
squares to T, and its entries to 6 places.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.array([[5.0, 2.0], [2.0, 2.0]])
V1 = np.array([2.0, 1.0]) / math.sqrt(5)
V2 = np.array([1.0, -2.0]) / math.sqrt(5)
assert np.allclose(T @ V1, 6 * V1) and np.allclose(T @ V2, V2)
R6 = math.sqrt(6)
ROOT = (np.array([[4 * R6 + 1, 2 * R6 - 2], [2 * R6 - 2, R6 + 4]])) / 5
assert np.allclose(ROOT @ ROOT, T, atol=1e-12)
assert np.allclose(ROOT, [[2.159592, 0.579796], [0.579796, 1.289898]], atol=5e-7)
assert np.allclose(ROOT, R6 * np.outer(V1, V1) + np.outer(V2, V2), atol=1e-12)
U = np.linspace(0, 2 * math.pi, 241)
CIRC = np.stack([np.cos(U), np.sin(U)])

ALT = ("Two panels. Left: the graph of sqrt(t) for t from 0 to 7, with the points t = 1 and t = 6 marked on the axis "
       "and dashed lines up to the graph at heights 1 and sqrt 6, about 2.45. Right: the unit circle, a long thin "
       "ellipse, the image under T, with the semi-axes 6 along the direction (2, 1) and 1 along (1, -2), and a "
       "shorter ellipse, the image under sqrt(T), with the semi-axes sqrt 6 and 1 along the same directions. The "
       "three curves touch at the two ends of the short axis.")


@figure("n7-gelf-functional-calculus", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.25), aspect="equal", alt=ALT)
def calculus(left, right):
    left.axes(0, 7, 0, 2.9, xlabel="t", ylabel="", xticks=[1, 6], yticks=[1, R6],
              yticklabels=["1", r"\sqrt6"], over=0.3, zero="0")
    left.function(math.sqrt, 0, 7, n=400, color="series1")
    for s in (1.0, 6.0):
        left.helper((s, 0), (s, math.sqrt(s)))
        left.helper((0, math.sqrt(s)), (s, math.sqrt(s)))
        left.point((s, 0), r=1.6, color="series2")
        left.point((s, math.sqrt(s)), r=1.4, color="series1")
    left.caption = r"$\sqrt{t}$ on $\sigma(T)$"
    right.view(-6.2, 6.6, -3.0, 3.1)
    for v, n in ((V1, 6.2), (V2, 1.6)):
        right.helper(tuple(-n * v), tuple(n * v))
    right.path(list(CIRC.T), color="muted", width=0.6, closed=True)
    right.curve(list((T @ CIRC).T), color="series1")
    right.curve(list((ROOT @ CIRC).T), color="series2")
    right.label(tuple(6 * V1), "T", pos="right", color="series1", gap=4)
    right.label(tuple(R6 * V1), r"\sqrt{T}", pos="right", color="series2", gap=4)
    right.caption = r"$T$ and $\sqrt{T}$"
