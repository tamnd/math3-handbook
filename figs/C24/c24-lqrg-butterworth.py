"""C24, Chapter 6, fig:lqrg-butterworth. The roots of the optimal loop of the double integrator (Section 6.5).

For the price of the integral of x^2 + rho u^2 the optimal gain is K = (-rho^(-1/2), -sqrt(2) rho^(-1/4)), and the
closed loop has the characteristic polynomial s^2 + sqrt(2) rho^(-1/4) s + rho^(-1/2). The program checks that its
roots are the stable eigenvalues rho^(-1/4) (-1 +- i) / sqrt 2 of the Hamiltonian matrix, for rho from 100 to 0.01,
and draws them with dots at rho = 100, 1 and 0.01.
"""

import numpy as np

from mhb.figlib import figure

A = np.array([[0, 1], [0, 0]], dtype=float)
B = np.array([0, 1], dtype=float)
Q = np.diag([1.0, 0.0])


def roots(rho):
    K = np.array([-rho ** -0.5, -np.sqrt(2) * rho ** -0.25])
    ev = np.linalg.eigvals(A + np.outer(B, K))
    H = np.block([[A, -np.outer(B, B) / rho], [-Q, -A.T]])
    hv = np.linalg.eigvals(H)
    stable = np.sort_complex(hv[hv.real < 0])
    assert len(stable) == 2
    assert np.allclose(np.sort_complex(ev), stable, atol=1e-6 * rho ** -0.25)
    want = rho ** -0.25 * np.array([-1 - 1j, -1 + 1j]) / np.sqrt(2)
    assert np.allclose(np.sort_complex(ev), want, atol=1e-9 * max(1, rho ** -0.25))
    return np.sort_complex(ev)


RHOS = np.logspace(2, -2, 161)
PATH = np.array([roots(r) for r in RHOS])
UP = np.column_stack([PATH[:, 1].real, PATH[:, 1].imag])
DOWN = np.column_stack([PATH[:, 0].real, PATH[:, 0].imag])
DOTS = {100: roots(100), 1: roots(1), 0.01: roots(0.01)}
assert abs(abs(DOTS[100][0]) - 0.316228) < 1e-6 and abs(abs(DOTS[0.01][0]) - 3.162278) < 1e-6
# each path lies on a ray at 45 degrees to the negative real axis
assert np.allclose(UP[:, 0], -UP[:, 1]) and np.allclose(DOWN[:, 0], DOWN[:, 1])

ALT = ("The left half of the complex plane with a dashed half circle of radius 1. Two segments leave the origin at "
       "45 degrees above and below the negative real axis and end at a distance of about 3.2. Dots on each segment "
       "mark the roots for rho = 100 near the origin, for rho = 1 on the circle, and for rho = 0.01 at the far end. "
       "The label rho = 1 stands left of the circle, the label rho = 100 right of the imaginary axis at the height "
       "of its dot, and the numbers of the imaginary axis stand right of the axis.")

NAME = {100: r"\rho = 100", 1: r"\rho = 1", 0.01: r"\rho = 0.01"}
# where each label goes: the anchor and the side of the anchor on which the text stands. The label for rho = 1
# ends at Re s = -0.95, left of the half circle, and the label for rho = 100 stands right of the imaginary axis.
LAB = {100: ((0.1, DOTS[100][1].imag), "right"), 1: ((-0.95, 0.45), "left"), 0.01: (None, "left")}
# the label for rho = 1 must stay clear of the half circle and of the ray: at its height (0.35 to 0.55) the
# circle has Re s <= -0.83 and the ray Re s >= -0.55, both right of its right edge
assert -np.sqrt(1 - 0.55 ** 2) > -0.95 + 0.1 and -0.55 > -0.95 + 0.1


@figure("c24-lqrg-butterworth", size=(3.4, 3.2), aspect="equal", alt=ALT)
def butterworth(c):
    c.view(-3.6, 1.4, -2.9, 2.9)
    c.axes(-3.3, 0.4, -2.6, 2.6, xlabel=r"\operatorname{Re} s", ylabel=r"\operatorname{Im} s",
           xticks=[-3, -2, -1], yticks=[-2, -1, 1, 2], origin=(0, 0), zero="", over=0.25,
           bare=("x-1", "y-2", "y-1", "y1", "y2"))
    for y in (-2, -1, 1, 2):        # the numbers of the imaginary axis stand right of it, away from the circle
        c.label((0, y), f"{y}", pos="right", size="footnotesize", gap=2.6)
    c.arc((0, 0), 1.0, 90, 270, color="muted", dash="dashed")
    c.curve(UP, color="accent", width=1.1)
    c.curve(DOWN, color="accent", width=1.1)
    for rho, r in DOTS.items():
        at, pos = LAB[rho]
        if at is None:
            c.point((r[1].real, r[1].imag), label=NAME[rho], pos=pos, halo=True)
        else:
            c.point((r[1].real, r[1].imag))
            c.label(at, NAME[rho], pos=pos)
        c.point((r[0].real, r[0].imag))
