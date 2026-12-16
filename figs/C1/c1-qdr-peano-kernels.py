"""C1, Chapter 6, fig:qdr-peano-kernels. The Peano kernels of the trapezoidal rule and of Simpson's rule.

(a) The trapezoidal rule on [0, 1], E(f) = int f - (f(0) + f(1))/2, has the kernel K(t) = E((x - t)_+), which is
-t(1 - t)/2. (b) Simpson's rule on [-1, 1], E(f) = int f - (f(-1) + 4 f(0) + f(1))/3, has the kernel
K(t) = E((x - t)_+^3)/3! = -(1 - |t|)^3 (1 + 3|t|)/72. The program applies the rules to the truncated powers at 201
values of t and checks the closed forms to 1e-14, the sign, and the integrals -1/12 and -1/90.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

T1 = np.linspace(0, 1, 201)
T2 = np.linspace(-1, 1, 201)


def trap_kernel(t):
    return (1 - t) ** 2 / 2 - ((0.0) + (1 - t)) / 2


def simp_kernel(t):
    exact = (1 - t) ** 4 / 4  # int_{-1}^{1} (x - t)_+^3 dx
    rule = (max(-1 - t, 0) ** 3 + 4 * max(-t, 0) ** 3 + (1 - t) ** 3) / 3
    return (exact - rule) / 6


K1 = np.array([trap_kernel(t) for t in T1])
K2 = np.array([simp_kernel(t) for t in T2])
assert np.allclose(K1, -T1 * (1 - T1) / 2, atol=1e-14)
assert np.allclose(K2, -(1 - abs(T2)) ** 3 * (1 + 3 * abs(T2)) / 72, atol=1e-14)
assert (K1 <= 0).all() and (K2 <= 1e-16).all()
assert abs(np.trapezoid(K1, T1) + 1 / 12) < 1e-5 and abs(np.trapezoid(K2, T2) + 1 / 90) < 1e-5

YS = 9.0  # panel (b) is drawn 9 times taller; its tick labels give the true values

ALT = ("Two panels. (a) Over t from 0 to 1, the trapezoidal kernel is a parabola below the axis, zero at both ends "
       "and lowest, -1/8, at t = 1/2. (b) Over t from -1 to 1, the Simpson kernel is a bell shape below the axis, "
       "zero at both ends and lowest, -1/72, at t = 0. Both kernels keep one sign.")


@figure("c1-qdr-peano-kernels", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def kernels(a, b):
    a.axes(0, 1, -0.14, 0.02, xlabel="t", ylabel="", xticks=[0, 0.5, 1], yticks=[-0.125, 0],
           yticklabels=["-1/8", "0"], origin=(0, 0), zero="", over=0.08, grid=True)
    a.curve([(float(t), float(k)) for t, k in zip(T1, K1)], color="accent", width=style.CURVE)
    a.caption = "trapezoidal rule on [0, 1]"
    b.axes(-1, 1, -0.14, 0.02, xlabel="t", ylabel="", xticks=[-1, 0, 1], yticks=[-0.125, 0],
           yticklabels=["-1/72", "0"], origin=(-1, 0), zero="", over=0.15, grid=True)
    b.curve([(float(t), float(k) * YS) for t, k in zip(T2, K2)], color="accent", width=style.CURVE)
    b.caption = "Simpson's rule on [-1, 1]"
