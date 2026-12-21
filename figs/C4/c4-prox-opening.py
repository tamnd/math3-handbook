"""C4, Chapter 10, fig:prox-opening. A least squares level set meets the l1 ball at a corner and the l2 ball at a
smooth point.

The function is f(x) = (1/2) (x - c)^T Q (x - c) with Q = [[1, 1/2], [1/2, 1]] and c = (2, 1/2). Panel (a) minimizes f
over the l1 ball ||x||_1 <= 1. The minimizer is the corner (1, 0): there -grad f = (5/4, 1) = (5/4)(1, 4/5) lies in the
normal cone {t (1, s) : t >= 0, |s| <= 1} of the ball, and f(1, 0) = 7/8. In the penalty form of section 10.4 this is
the lasso solution for the weight lambda = 5/4, as the program checks with soft thresholding. Panel (b) minimizes f
over the l2 ball ||x||_2 <= 1; the minimizer x = (Q + mu I)^{-1} Q c with ||x|| = 1 has two nonzero entries. Both panels
draw the level curves f = f* through the minimizer and f = f*/2 and f*/5 inside it."""

import math

import numpy as np

from mhb.figlib import FULL, figure

Q = np.array([[1.0, 0.5], [0.5, 1.0]])
C = np.array([2.0, 0.5])


def f(x):
    d = np.asarray(x) - C
    return 0.5 * float(d @ Q @ d)


def grad(x):
    return Q @ (np.asarray(x) - C)


X1 = np.array([1.0, 0.0])
g = -grad(X1)
assert np.allclose(g, (1.25, 1.0)) and abs(g[1] / g[0]) <= 1 and abs(f(X1) - 0.875) < 1e-15
# the same point as the lasso solution for lambda = 5/4: x = prox of lambda ||.||_1 at a fixed point of the step
LAM = 1.25
y = X1 - grad(X1)
assert np.allclose(np.sign(y) * np.maximum(np.abs(y) - LAM, 0), X1)


def ridge():
    lo, hi = 0.0, 10.0
    for _ in range(200):
        mu = (lo + hi) / 2
        x = np.linalg.solve(Q + mu * np.eye(2), Q @ C)
        lo, hi = (mu, hi) if np.linalg.norm(x) > 1 else (lo, mu)
    return x, mu


X2, MU = ridge()
assert abs(np.linalg.norm(X2) - 1) < 1e-12 and abs(X2[0] - 0.8858) < 1e-4 and abs(X2[1] - 0.4640) < 1e-4
assert np.allclose(-grad(X2), MU * X2)
# no point of the l1 ball does better than the corner
for s in np.linspace(0, 2 * math.pi, 3601):
    p = np.array([math.cos(s), math.sin(s)])
    p = p / (abs(p[0]) + abs(p[1]))
    assert f(p) >= f(X1) - 1e-12
    q = np.array([math.cos(s), math.sin(s)])
    assert f(q) >= f(X2) - 1e-12

V, W = np.linalg.eigh(Q)


def level(v, n=240):
    """The ellipse f = v around c."""
    r = math.sqrt(2 * v)
    return [tuple(map(float, C + W @ np.array([r * math.cos(t) / math.sqrt(V[0]), r * math.sin(t) / math.sqrt(V[1])])))
            for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


ALT = ("Two panels with the same nested tilted ellipses, the level curves of a least squares function around the "
       "point c = "
       "(2, 0.5). (a) The diamond |x_1| + |x_2| <= 1, shaded. The smallest ellipse that touches it meets it at the "
       "corner (1, 0) on the x_1 axis, so the second entry of the solution is zero. (b) The unit disk, shaded. The "
       "smallest ellipse that touches it meets it at a point near (0.89, 0.46), where both entries are nonzero.")


def panel(c, ball, x, word):
    c.view(-1.35, 4.3, -1.3, 1.95)
    c.axes(-1.2, 3.9, -1.2, 1.6, xlabel="x_1", ylabel="x_2", xticks=(), yticks=(), zero="", over=0.2)
    c.region(ball, color="accent", edge="accent")
    v = f(x)
    for k, w in ((1, 1.1), (0.5, 0.6), (0.2, 0.6)):
        c.polygon(level(k * v), color="ink" if k == 1 else "muted", width=w)
    c.point(tuple(map(float, C)), color="ink", r=1.4)
    c.label(tuple(map(float, C)), "c", pos="above right", size="footnotesize", halo=True)
    c.point(tuple(map(float, x)), color="accent", r=1.8)
    c.label(tuple(map(float, x)), "x^*", pos="above right" if word == "lasso" else "above left", size="footnotesize",
            halo=True)
    c.caption = word


@figure("c4-prox-opening", size=(FULL, 2.3), panels=2, alt=ALT)
def opening(a, b):
    panel(a, [(1, 0), (0, 1), (-1, 0), (0, -1)], X1, "lasso")
    panel(b, [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 180, endpoint=False)], X2, "ridge")
