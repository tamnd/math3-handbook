"""N10, Chapter 10, fig:chao-opening. Two solutions of the Lorenz system x' = 10 (y - x), y' = x (28 - z) - y,
z' = x y - 8 z / 3 that start 10^-8 apart, at (1, 1, 1) and (1 + 10^-8, 1, 1).

The program follows both by the classical Runge-Kutta method with step 0.005 up to t = 40 and draws x(t) for the
first in the accent and for the second dashed in ink, at every fourth step. The two stay within 10^-4 of each other
up to t = 20, first move apart by more than 1 after t = 30, and later differ by more than 10. The program checks
this, and checks that halving the step changes x(t) by less than 10^-3 up to t = 20, so that what the picture shows
up to there is the true solution and not an error of the method.
"""

from chaokit import lorenz_orbit

from mhb.figlib import FULL, figure, style

H, N = 0.005, 8000
A = lorenz_orbit([1.0, 1.0, 1.0], H, N)
B = lorenz_orbit([1.0 + 1e-8, 1.0, 1.0], H, N)
FINE = lorenz_orbit([1.0, 1.0, 1.0], H / 2, N)          # half the step, up to t = 20
D = [abs(a[0] - b[0]) for a, b in zip(A, B)]
assert max(D[:4001]) < 1e-4
T1 = next(k for k in range(N + 1) if D[k] > 1) * H
assert 30 < T1 < 35, T1
assert max(D[int(30 / H):]) > 10
assert max(abs(A[k][0] - FINE[2 * k][0]) for k in range(2001)) < 1e-3
SY = 0.25        # the canvas shrinks x by SY

ALT = ("Two curves of x against t from 0 to 40, swinging between about minus 18 and 18, now on one side of zero and "
       "now on the other. Up to a dashed vertical line at t of about 32.5 the solid and the dashed curve lie on top "
       "of each other; after that they part and swing independently.")


@figure("n10-chao-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def opening(c):
    c.view(-2.5, 43, -20 * SY - 0.8, 20 * SY + 0.6)
    pts = lambda P: [(k * H, SY * P[k][0]) for k in range(0, N + 1, 4)]
    c.curve(pts(A), color="accent")
    c.curve(pts(B), color="ink", dash="dashed", width=style.VECTOR)
    c.axes(0, 40, -20 * SY, 20 * SY, xlabel="t", ylabel="x", xticks=[0, 10, 20, 30, 40],
           yticks=[-15 * SY, 0, 15 * SY], yticklabels=["-15", "0", "15"], origin=(0, -20 * SY), zero="", over=1.5)
    c.path([(0, 0), (40, 0)], color="light", width=style.GRID)
    c.helper((T1, -20 * SY), (T1, 20 * SY))
