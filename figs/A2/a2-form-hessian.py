"""A2, Chapter 10, fig:form-hessian. Level curves of f(x, y) = x^4 - 2x^2 + y^2 near its critical points.

f has minima at (1, 0) and (-1, 0) with f = -1, and a saddle at (0, 0) with f = 0. The Hessian there is
diag(8, 2) at the minima, a positive definite form, and diag(-4, 2) at the saddle, of signature (1, 1). A level
curve f = c is the set y = +-sqrt(c - x^4 + 2x^2), on the x where the root is real: x^2 between 1 - sqrt(1 + c) and
1 + sqrt(1 + c). The method: the program checks the gradient and the Hessian at the three points, builds each
level curve as closed loops with the exact end points, and checks f = c along each loop.
"""

import numpy as np

from mhb.figlib import HALF, figure, style


def f(x, y):
    return x ** 4 - 2 * x ** 2 + y ** 2


def grad(x, y):
    return np.array([4 * x ** 3 - 4 * x, 2 * y])


def hess(x, y):
    return np.diag([12 * x ** 2 - 4, 2.0])


for p in ((1, 0), (-1, 0), (0, 0)):
    assert np.allclose(grad(*p), 0)
assert np.allclose(hess(1, 0), np.diag([8, 2])) and np.allclose(hess(0, 0), np.diag([-4, 2]))


def loops(c, n=90):
    """The level curve f = c as a list of closed loops (one for each x-interval where it lives)."""
    r = np.sqrt(1 + c)
    hi = np.sqrt(1 + r)
    if c < 0:
        lo = np.sqrt(1 - r)
        spans = [(lo, hi), (-hi, -lo)]
    else:
        spans = [(-hi, hi)]
    out = []
    for x0, x1 in spans:
        u = np.linspace(0, np.pi, n)
        x = (x0 + x1) / 2 - (x1 - x0) / 2 * np.cos(u)        # dense near the end points
        y = np.sqrt(np.maximum(c - x ** 4 + 2 * x ** 2, 0))
        out.append(list(zip(x, y)) + list(zip(x[::-1], -y[::-1])))
    return out


LEVELS = [(-0.8, "accent"), (-0.5, "accent"), (-0.2, "accent"), (0.0, "ink"), (0.35, "muted"),
          (1.0, "muted")]
for c, _ in LEVELS:
    for loop in loops(c):
        assert np.allclose([f(x, y) for x, y in loop], c, atol=1e-9)

ALT = ("Level curves of a function with two wells. Around each of two coloured dots at (1, 0) and (-1, 0) there "
       "are three nested coloured ovals. A black figure-eight curve crosses itself at a black dot at the origin. "
       "Outside it, two grey closed curves go around both wells.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("a2-form-hessian", size=(HALF + 1.6, 2.4), alt=ALT)
def hessian(cv):
    halo_axes(cv, -1.8, 1.8, -1.6, 1.6, xticks=[-1, 1], yticks=[-1, 1], zero="")
    for c, col in LEVELS:
        for loop in loops(c):
            cv.path(loop, color=col, width=style.CURVE if col == "ink" else style.VECTOR, closed=True)
    cv.point((1, 0), color="accent", r=2.2)
    cv.point((-1, 0), color="accent", r=2.2)
    cv.point((0, 0), color="ink", r=2.2)
