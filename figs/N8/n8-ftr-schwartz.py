"""N8, Chapter 5, fig:ftr-schwartz. Three functions of S(R) (solid) and their transforms (dashed), on [-3, 3].

(a) e^{-pi x^2}, its own transform. (b) x e^{-pi x^2}, whose transform -i xi e^{-pi xi^2} has the imaginary part
-xi e^{-pi xi^2} drawn. (c) The mollifier psi(x) = e^{-1/(1 - x^2)} on (-1, 1), 0 outside, of height e^{-1} = 0.368,
and its transform computed by the midpoint rule with 4000 points: psi^(0) = 0.4440, first zero 0.7952, near 0.80.
The program checks (a) and (b) by the midpoint rule at xi = 0.5, 1.3 and finds the zero by bisection on [0.5, 1.2].
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def psi(x):
    return math.exp(-1 / (1 - x * x)) if abs(x) < 1 else 0.0


def mid(fun, a, b, m):
    h = (b - a) / m
    return sum(fun(a + (k + 0.5) * h) for k in range(m)) * h


def psi_hat(xi):
    return mid(lambda x: psi(x) * math.cos(2 * PI * x * xi), -1, 1, 4000)


def g(x):
    return math.exp(-PI * x * x)


for xi in (0.5, 1.3):
    assert abs(mid(lambda x: g(x) * math.cos(2 * PI * x * xi), -8, 8, 20000) - g(xi)) < 1e-14
    assert abs(-mid(lambda x: x * g(x) * math.sin(2 * PI * x * xi), -8, 8, 20000) + xi * g(xi)) < 1e-14
assert round(psi_hat(0), 4) == 0.4440 and round(psi(0), 3) == 0.368
a, b = 0.5, 1.2
for _ in range(30):
    m = (a + b) / 2
    a, b = (a, m) if psi_hat(a) * psi_hat(m) <= 0 else (m, b)
assert round(a, 4) == 0.7952 and round(a, 2) == 0.80

ALT = ("Three panels over [-3, 3], each with a function drawn solid and its transform dashed. (a) The Gaussian "
       "e^(-pi x^2), equal to its transform. (b) The odd function x e^(-pi x^2) and the odd curve -xi e^(-pi xi^2). "
       "(c) A bump of height 0.368 that vanishes outside (-1, 1), and its transform, of height 0.444 at 0, with a "
       "first zero near 0.80 and small waves that never stop.")


@figure("n8-ftr-schwartz", size=(FULL * 0.95, 1.7), panels=3, share=False, aspect="auto", alt=ALT)
def schwartz(a, b, c):
    a.axes(-3.1, 3.1, 0, 1.1, xlabel="", ylabel="", xticks=[-3, 3], yticks=[1], origin=(-3.1, 0), over=0.15)
    a.function(g, -3, 3, n=300, color="series1", width=0.9)
    a.function(g, -3, 3, n=300, color="series2", width=0.9, dash="dashed")
    a.caption = r"$e^{-\pi x^2}$"
    b.axes(-3.1, 3.1, -0.4, 0.4, xlabel="", ylabel="", xticks=[-3, 3], yticks=[-0.3, 0, 0.3], origin=(-3.1, -0.4),
           over=0.08, zero="")
    b.path([(-3.1, 0), (3.1, 0)], color="muted", width=0.4)
    b.function(lambda x: x * g(x), -3, 3, n=300, color="series1", width=0.9)
    b.function(lambda x: -x * g(x), -3, 3, n=300, color="series2", width=0.9, dash="dashed")
    b.caption = r"$x e^{-\pi x^2}$"
    c.axes(-3.1, 3.1, -0.1, 0.5, xlabel="", ylabel="", xticks=[-3, -1, 1, 3], yticks=[0, 0.4], origin=(-3.1, -0.1),
           over=0.08, zero="")
    c.path([(-3.1, 0), (3.1, 0)], color="muted", width=0.4)
    c.function(psi, -3, 3, n=600, color="series1", width=0.9)
    c.function(psi_hat, -3, 3, n=240, color="series2", width=0.9, dash="dashed")
    c.caption = r"$\psi$"
