"""N8, Chapter 5, fig:ftr-riemann-lebesgue. The transform sin(pi xi)/(pi xi) of the box on [0, 10], with the envelope.

The envelope is +-1/(pi xi), drawn dashed where it is at most 1.1 in size. The zeros are the integers 1, ..., 10. At
xi = 9.5 the transform is -1/(9.5 pi) = -0.0335. The program computes the transform at xi = 0.3, 2.5, 9.5 by the
midpoint rule on [-1/2, 1/2] and checks the zeros and the value at 9.5.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def sinc(xi):
    return 1.0 if xi == 0 else math.sin(PI * xi) / (PI * xi)


M = 20000
for xi in (0.3, 2.5, 9.5):
    assert abs(sum(math.cos(2 * PI * (-0.5 + (k + 0.5) / M) * xi) for k in range(M)) / M - sinc(xi)) < 1e-7
assert all(abs(sinc(k)) < 1e-15 for k in range(1, 11))
assert round(sinc(9.5), 4) == -0.0335 and round(1 / (9.5 * PI), 4) == 0.0335
X0 = 1 / (1.1 * PI)

ALT = ("The curve sin(pi xi)/(pi xi) for xi from 0 to 10: it starts at 1, crosses zero at every integer, and its "
       "waves shrink slowly between the dashed curves 1/(pi xi) and -1/(pi xi). At xi = 9.5, marked by a dot, the "
       "value is still -0.0335.")


@figure("n8-ftr-riemann-lebesgue", size=(FULL * 0.85, 1.9), aspect="auto", alt=ALT)
def riemann_lebesgue(c):
    c.axes(0, 10.2, -0.35, 1.1, xlabel=r"\xi", ylabel="", xticks=[1, 2, 5, 10], yticks=[-0.2, 1], over=0.3)
    c.function(lambda t: 1 / (PI * t), X0, 10, n=300, color="muted", width=0.6, dash="dashed")
    c.function(lambda t: -1 / (PI * t), 1 / (0.35 * PI), 10, n=300, color="muted", width=0.6, dash="dashed")
    c.function(sinc, 0, 10, n=1500, color="series1", width=0.8)
    c.point((9.5, sinc(9.5)), r=1.2, color="series1")
