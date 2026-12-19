"""C3, Chapter 5, fig:svdc-image. A 48 by 48 grey picture (_svdc.picture) and its truncated SVDs of ranks 1, 5 and 20.

The program computes the SVD of the picture and checks the numbers in the text: the picture has rank 25 (sigma_26 is below
1e-15 sigma_1); sigma_2 / sigma_1 = 0.39, sigma_6 / sigma_1 = 0.14 and sigma_21 / sigma_1 = 0.027; the relative
errors in the Frobenius norm of the ranks 1, 5 and 20 are 0.50, 0.23 and 0.039, and each equals the square root of the sum of the squares of the singular values that were dropped, as the
Eckart-Young theorem says."""

import math

import numpy as np

from _svdc import grey, picture
from mhb.figlib import FULL, figure

P = picture()
U, S, Vt = np.linalg.svd(P)
assert S[24] > 1e-2 * S[0] and S[25] < 1e-15 * S[0]
RANKS = (1, 5, 20)
APPROX = {k: U[:, :k] * S[:k] @ Vt[:k] for k in RANKS}
ERR = {k: np.linalg.norm(P - APPROX[k]) / np.linalg.norm(P) for k in RANKS}
for k in RANKS:
    assert abs(np.linalg.norm(P - APPROX[k]) - math.sqrt(np.sum(S[k:] ** 2))) < 1e-12
for k, r, f in ((1, 0.39, 0.50), (5, 0.14, 0.23), (20, 0.027, 0.039)):
    assert round(S[k] / S[0], 3 if r < 0.1 else 2) == r and round(ERR[k], 3 if f < 0.1 else 2) == f

ALT = ("Four grey squares side by side. The first is the picture: a light background that darkens to the right, "
       "a dark disc at the upper left, a mid-grey square at the lower right and a dark diagonal bar at the upper "
       "right. The rank 1 approximation is a pattern of horizontal and vertical bands. Rank 5 shows the disc and the "
       "square with soft edges, and a smeared bar with ripples around it. Rank 20 is close to the picture.")


@figure("c3-svdc-image", size=(FULL, 1.75), panels=4, alt=ALT)
def image(a, b, c, d):
    grey(a, P, 0, 0, 1)
    a.caption = "picture"
    for cv, k in zip((b, c, d), RANKS):
        grey(cv, APPROX[k], 0, 0, 1)
        cv.caption = f"$k = {k}$"
