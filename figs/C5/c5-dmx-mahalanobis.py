"""C5, Chapter 1, fig:dmx-mahalanobis. The 221 eruptions of Old Faithful with a measured duration, in standardized
units (the z-scores of the wait and the duration). Around the mean, the dashed circles are the points at Euclidean
distance 1 and 2 in these units, and the ellipses are the points at Mahalanobis distance 1 and 2. The points A and B
are both at Euclidean distance 2 from the mean. The program checks the correlation -0.687, the Mahalanobis distances
3.574 of A and 1.540 of B, and that 47 and 205 eruptions lie within Mahalanobis distance 1 and 2."""

import math

import numpy as np

from _dmx import cov, geyser, standardize
from mhb.figlib import WIDE, figure

X = geyser()
Z = standardize(X)
R = cov(Z)
RI = np.linalg.inv(R)
RHO = R[0, 1]
assert round(RHO, 3) == -0.687
A = np.array([math.sqrt(2), math.sqrt(2)])
B = np.array([math.sqrt(2), -math.sqrt(2)])
DA, DB = math.sqrt(A @ RI @ A), math.sqrt(B @ RI @ B)
assert (round(DA, 3), round(DB, 3)) == (3.574, 1.540)
DM = np.sqrt(np.einsum("ij,jk,ik->i", Z, RI, Z))
assert [int((DM <= 1).sum()), int((DM <= 2).sum())] == [47, 205]

ALT = ("A scatter plot of 221 points in standardized units, falling from upper left to lower right. Around the "
       "origin are two dashed circles of radius 1 and 2, and two tilted ellipses for Mahalanobis distance 1 and 2, "
       "long along the falling diagonal. Point A, at the upper right, is on the outer circle but far outside the "
       "ellipses. Point B, at the lower right, is on the same circle and inside the outer ellipse.")


def ellipse(r, n=160):
    """The points z with z^T R^-1 z = r^2: z = r L u for u on the unit circle, R = L L^T."""
    L = np.linalg.cholesky(R)
    t = np.linspace(0, 2 * math.pi, n)
    return [tuple(r * L @ (math.cos(s), math.sin(s))) for s in t]


@figure("c5-dmx-mahalanobis", size=(WIDE, 2.9), alt=ALT)
def mahalanobis(c):
    c.axes(-2.6, 2.7, -2.6, 2.4, xlabel=r"z_{\text{wait}}", ylabel=r"z_{\text{dur}}", xticks=[-2, -1, 0, 1, 2],
           yticks=[-2, -1, 0, 1, 2], origin=(-2.6, -2.6), zero="", over=0.2)
    for z in Z:
        c.point(tuple(z), color="muted", r=0.9)
    for r in (1, 2):
        c.circle((0, 0), r, color="ink", width=0.6, dash="dashed")
        c.path(ellipse(r), color="accent", width=1.1)
    c.point(tuple(A), "A", pos="right", color="accent", r=1.8)
    c.point(tuple(B), "B", pos="right", color="accent", r=1.8)
