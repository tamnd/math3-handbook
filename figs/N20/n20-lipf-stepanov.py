"""N20, Chapter 2, fig:lipf-stepanov. A function with jumps between two Lipschitz functions that touch it at 0.

On B = (-1, 1) the function f is y^2/2 or -y^2/2, in turn, on the intervals between the numbers 0.7^j and between their
negatives. The program computes u(x) = sup (f(y) - |x - y|) and v(x) = inf (f(y) + |x - y|) over y in B and checks
v <= f <= u, the constant 1, and u(0) = f(0) = v(0).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = 0.7
J = 14
CUTS = [R ** j for j in range(J + 1)]          # 1 > 0.7 > 0.49 > ...


def pieces():
    """The pieces (a, b, sign) of f; between -R^J and R^J the picture shows one point."""
    out = []
    for j in range(J):
        s = 1 if j % 2 == 0 else -1
        out += [(CUTS[j + 1], CUTS[j], s), (-CUTS[j], -CUTS[j + 1], -s)]
    return sorted(out)


PIECES = pieces()


def upper(x, sign=1):
    """The largest value of sign f(y) - |x - y| on the closed pieces. y^2/2 has slopes below 1, so on each piece the best y
    is the point nearest to x."""
    best = -abs(x)
    for a, b, s in PIECES:
        y = min(max(x, a), b)
        best = max(best, sign * s * y * y / 2 - abs(x - y))
    return best


def u(x):
    return upper(x)


def v(x):
    return -upper(x, -1)


for x in np.linspace(-0.95, 0.95, 39):         # the shortcut in upper against a direct search
    direct = max([-abs(x)] + [s * y * y / 2 - abs(x - y) for a, b, s in PIECES for y in np.linspace(a, b, 201)])
    assert -1e-12 <= u(x) - direct < 3e-3
XS = sorted(set(np.linspace(-1, 1, 1601)) | {s * c for c in CUTS for s in (-1, 1)} | {0.0})
U, V = [u(x) for x in XS], [v(x) for x in XS]
for F in (U, V):
    assert all(abs(q - p) <= (b - a) * (1 + 1e-9) for a, b, p, q in zip(XS, XS[1:], F, F[1:]))
for a, b, s in PIECES:
    for y in np.linspace(a, b, 21)[1:-1]:
        assert v(y) <= s * y * y / 2 + 1e-12 and s * y * y / 2 <= u(y) + 1e-12
assert math.isclose(u(0), 0, abs_tol=1e-9) and math.isclose(v(0), 0, abs_tol=1e-9)
ALT = ("A thick graph of separate arcs that jump between a parabola that opens upward and one that opens downward. The arcs "
       "become short and flat near 0. A thin broken line runs above all arcs and another one below, and both touch the graph at "
       "0.")


@figure("n20-lipf-stepanov", size=(FULL * 0.85, 2.5), alt=ALT)
def draw(c):
    c.axes(-1, 1, -0.5, 0.5, xlabel="", ylabel="", xticks=[-1, 1], xticklabels=["", ""], yticks=[-0.5, 0.5], yticklabels=[r"-\frac12", r"\frac12"],
           zero="", over=0.07)
    c.label((-1, 0), "-1", pos="left", size="footnotesize", gap=4)
    c.label((1, 0), "1", pos="below", size="footnotesize", gap=4)
    c.label((1.07, 0), "y", pos="right", gap=2)
    c.path(list(zip(XS, U)), color="ink", width=0.6)
    c.path(list(zip(XS, V)), color="ink", width=0.6)
    for a, b, s in PIECES:
        n = 24 if b - a > 0.05 else 4
        c.path([(y, s * y * y / 2) for y in np.linspace(a, b, n)], color="accent", width=1.6)
    c.point((0, 0), color="accent", r=2.0)
    x = -0.86
    c.label((x, u(x)), "u", pos="above left", gap=3)
    c.label((-x, v(-x)), "v", pos="below right", gap=3)
    c.label((0.86, 0.43), "f", pos="above left", color="accent", gap=2)
