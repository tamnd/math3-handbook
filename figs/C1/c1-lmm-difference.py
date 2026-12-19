"""C1, Chapter 11, fig:lmm-difference. Solutions x_0, ..., x_30 of three linear difference equations of order 2
with x_0 = 1, x_1 = 1: x_{n+2} - 1.8 cos(0.5) x_{n+1} + 0.81 x_n = 0 (roots 0.9 e^{+-0.5 i}, inside the circle),
x_{n+2} - 2 x_{n+1} + x_n = 0 (a double root 1; here the solution is constant, so the figure uses x_1 = 1.1) and
x_{n+2} - 1.6 x_{n+1} + 0.55 x_n = 0 (roots 1.1 and 0.5). The program checks each sequence against the closed form
of thm:lmm-difference-equation."""

import cmath
import math

from mhb.figlib import FULL, figure

N = 30


def seq(a1, a0, x0, x1):
    x = [x0, x1]
    for n in range(N - 1):
        x.append(-a1 * x[-1] - a0 * x[-2])
    return x


A = seq(-1.8 * math.cos(0.5), 0.81, 1, 1)
B = seq(-2, 1, 1, 1.1)
C = seq(-1.6, 0.55, 1, 1)
z = 0.9 * cmath.exp(0.5j)
c1 = (1 - z.conjugate()) / (z - z.conjugate())  # x_n = 2 Re(c1 z^n) with x_0 = x_1 = 1
assert all(abs(A[n] - 2 * (c1 * z ** n).real) < 1e-12 for n in range(N + 1))
assert all(abs(B[n] - (1 + 0.1 * n)) < 1e-12 for n in range(N + 1))
p, q = (1 - 0.5) / (1.1 - 0.5), (1.1 - 1) / (1.1 - 0.5)  # x_n = p 1.1^n + q 0.5^n
assert all(abs(C[n] - (p * 1.1 ** n + q * 0.5 ** n)) < 1e-9 for n in range(N + 1))

ALT = ("Three panels of dots x_n against n from 0 to 30. Left: roots inside the circle, the dots swing above and "
       "below zero and die out. Middle: a double root at 1, the dots lie on a rising line from 1 to 4. Right: a root "
       "1.1 outside the circle, the dots rise slowly at first and then grow like 1.1^n, to 14.5 at n = 30.")


@figure("c1-lmm-difference", size=(FULL, 1.7), panels=3, cols=3, aspect="auto", alt=ALT)
def plot(a, b, c):
    for ax, xs, top, bot, name in ((a, A, 1.2, -0.8, "roots inside"), (b, B, 4.5, 0, "double root 1"),
                                   (c, C, 15, 0, "root 1.1")):
        # The n axis is at the foot of each panel, under the dots; in (a) a thin line marks the height 0.
        ax.axes(0, 31, bot, top, xlabel="n", ylabel="x_n", xticks=[0, 10, 20, 30], origin=(0, bot), zero="",
                grid=False, over=0.05)
        if bot < 0:
            ax.segment((0, 0), (31, 0), color="muted", width=0.4)
        for n, x in enumerate(xs):
            ax.point((n, x), r=0.9, color="accent")
        ax.caption = name
