"""C5, Chapter 9, fig:spc-spectrum. The six least eigenvalues of L_sym for the Gaussian graph on 150 simulated
points, 50 around each of (0, 0), (4, 0) and (2, 3.4) with standard deviation 0.7 (seed 20261902), for sigma = 0.5,
0.7, 1 and 2. The program checks the eigenvalues 0, 0.0025, 0.0099, 0.4600 for sigma = 0.7 and 0.3972, 0.9049 for
sigma = 2, and that for each sigma the largest jump among the six comes after the third eigenvalue."""

import numpy as np

from _spc import gaussian, lsym, smallest, three_blobs
from mhb.figlib import FULL, figure

X, G = three_blobs()
SIGMAS = [0.5, 0.7, 1.0, 2.0]
EV = {s: smallest(lsym(gaussian(X, s)))[0][:6] for s in SIGMAS}
assert [round(abs(v), 4) for v in EV[0.7][:4]] == [0.0, 0.0025, 0.0099, 0.46]
assert [round(v, 4) for v in EV[2.0][1:4]] == [0.3565, 0.3972, 0.9049]
for s in SIGMAS:
    assert np.argmax(np.diff(EV[s])) == 2, s      # the largest jump is from lambda_3 to lambda_4
assert max(v.max() for v in EV.values()) < 1.0

ALT = ("Four broken lines over the positions 1 to 6, one for each width sigma. For sigma = 0.5, 0.7 and 1 the line "
       "stays near zero for the first three positions and then jumps at the fourth, to about 0.28, 0.46 and 0.65. "
       "For sigma = 2 the second and third values already lie near 0.4, and the fourth is near 0.9.")


@figure("c5-spc-spectrum", size=(FULL, 2.2), aspect="auto", alt=ALT)
def spectrum(c):
    c.axes(0.5, 7.2, 0, 1.0, xlabel="j", ylabel=r"\lambda_j", xticks=range(1, 7), yticks=[0.25, 0.5, 0.75, 1.0],
           origin=(0.5, 0), zero="", over=0.1)
    for n, s in enumerate(SIGMAS):
        col, pts = f"series{n + 1}", list(zip(range(1, 7), EV[s]))
        c.path(pts, color=col, width=0.8, dash=["solid", "dashed", "dotted", "dash dot"][n])
        for p in pts:
            c.point(p, color=col, r=1.4)
        c.label((6, EV[s][5]), rf"\sigma = {s:g}", pos="right", color=col, size="scriptsize", gap=4)
