"""A2, Chapter 6, fig:jor-unstable. The eigenvalues of N_10 + eps E for eps = 1e-10 and eps = 1e-5.

E has a 1 in entry (10, 1). By prop:jor-perturbation the characteristic polynomial is x^10 - eps, so the eigenvalues
are the ten 10th roots of eps, on the circle of radius eps^(1/10). The method: the program computes the eigenvalues
with numpy and checks that their absolute values agree with eps^(1/10) to 1e-9; it plots the computed values.
"""

import numpy as np

from mhb.figlib import WIDE, figure

n = 10


def eig(eps):
    m = np.diag(np.ones(n - 1), 1)
    m[n - 1, 0] = eps
    return np.linalg.eigvals(m)


CASES = [(1e-10, "series1", r"\varepsilon = 10^{-10}"), (1e-5, "series2", r"\varepsilon = 10^{-5}")]
for eps, _, _ in CASES:
    assert np.allclose(np.abs(eig(eps)), eps ** (1 / n), atol=1e-9)

ALT = ("The complex plane with axes from minus 0.4 to 0.4. Ten points lie evenly on a circle of radius 0.1, the "
       "eigenvalues for epsilon equal to 10 to the minus 10. Ten more points lie on a circle of radius about 0.32, "
       "for epsilon equal to 10 to the minus 5. A hollow point at the origin marks the eigenvalue 0 of the shift.")


@figure("a2-jor-unstable", size=(WIDE, 2.9), alt=ALT)
def unstable(c):
    c.axes(-0.42, 0.42, -0.42, 0.42, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}",
           xticks=[-0.2, 0.2], yticks=[-0.2, 0.2], over=0.06, zero="")  # ticks clear of both circles
    for eps, col, name in CASES:
        r = eps ** (1 / n)
        c.circle((0, 0), r, color=col, width=0.5, dash="dashed")
        for z in eig(eps):
            c.point((z.real, z.imag), color=col, r=2.0)
        c.label((r * np.cos(np.pi / 4 + 0.15), r * np.sin(np.pi / 4 + 0.15)), name, pos="above right", color=col,
                size="footnotesize", gap=4)
    c.point((0, 0), hollow=True, r=2.2)
