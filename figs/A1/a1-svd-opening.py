"""A1, Chapter 13, fig:svd-opening. A = U Sigma V^T as three steps: turn, stretch, turn.

A = [[3, 0], [4, 5]]. V^T turns v1 = (1, 1)/sqrt 2 to e1 and v2 to e2 (a turn by -45 degrees). Sigma = diag(3 sqrt 5,
sqrt 5) stretches the axes. U turns e1 to u1 = (1, 3)/sqrt 10 and e2 to u2 = (-3, 1)/sqrt 10. Each panel shows the
image of the unit circle and of the vectors v1 (accent) and v2 (ink) after the steps so far. The method: the program
checks that V^T and U are rotations (determinant 1), and that the last panel equals the image under A. The first two
panels are drawn at a larger scale than the last two.
"""

import numpy as np
from c13kit import axes2, circle_pts, image, svd_checked

from mhb.figlib import FULL, figure, style

A = np.array([[3.0, 0.0], [4.0, 5.0]])
S, U, V = svd_checked(A)
assert np.isclose(np.linalg.det(U), 1) and np.isclose(np.linalg.det(V), 1)
STEPS = [np.eye(2), V.T, np.diag(S) @ V.T, U @ np.diag(S) @ V.T]
assert np.allclose(STEPS[-1], A)
NAMES = [r"$\mathbf{x}$", r"$V^{\mathsf T}\mathbf{x}$", r"$\Sigma V^{\mathsf T}\mathbf{x}$",
         r"$U\Sigma V^{\mathsf T}\mathbf{x} = A\mathbf{x}$"]
ALT = ("Four panels. The unit circle with v1 and v2; the same circle turned so that v1 and v2 lie on the axes; an "
       "ellipse stretched along the axes; the ellipse turned so that its axes lie along u1 and u2.")


@figure("a1-svd-opening", size=(FULL, 1.75), panels=4, share=False, alt=ALT)
def opening(*cs):
    for k, (c, M, name) in enumerate(zip(cs, STEPS, NAMES)):
        r = 1.6 if k < 2 else 7.2
        c.view(-r, r, -r, r)
        axes2(c, r)
        c.curve(circle_pts(), color="muted", width=style.CTRL)
        c.curve(image(M, circle_pts()))
        c.arrow((0, 0), M @ V[:, 0], color="accent")
        c.arrow((0, 0), M @ V[:, 1], color="ink")
        c.caption = name
