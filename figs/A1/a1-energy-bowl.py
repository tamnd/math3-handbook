"""A1, Chapter 12, fig:energy-bowl. Steepest descent on a round bowl and on a long bowl.

The energy f(x) = x^T S x / 2 with S = diag(1, 2) (lambda_max / lambda_min = 2) and S = diag(1, 10) (ratio 10). From
x0 = (10, 1) the method steps along -S x with the best step r^T r / r^T S r. The program draws the
level ellipses of f through the first five points and the first steps, and counts the steps until f falls below 1e-6 of f(x0): 4 for the round
bowl, 35 for the long one. Each step is at a right angle to the one before (checked).
"""

import numpy as np

from mhb.figlib import FULL, figure, style


def descent(S, x0, steps):
    xs = [np.array(x0, float)]
    for _ in range(steps):
        x = xs[-1]
        r = S @ x
        if r @ r < 1e-30:
            break
        xs.append(x - (r @ r) / (r @ S @ r) * r)
    for k in range(1, len(xs) - 1):
        assert abs((xs[k] - xs[k - 1]) @ (xs[k + 1] - xs[k])) < 1e-9 * (1 + np.linalg.norm(xs[k] - xs[k - 1]) ** 2)
    return xs


def count(S, x0):
    f = lambda x: x @ S @ x / 2
    xs = descent(S, x0, 500)
    return next(k for k, x in enumerate(xs) if f(x) < 1e-6 * f(xs[0]))


CASES = [(np.diag([1.0, 2.0]), (10.0, 1.0)), (np.diag([1.0, 10.0]), (10.0, 1.0))]
N = [count(S, x0) for S, x0 in CASES]
assert N == [4, 35]
ALT = ("Two panels of level ellipses with a zigzag path toward the centre. On the round bowl the path reaches the "
       "centre in a few steps; on the long bowl it zigzags many times.")


@figure("a1-energy-bowl", size=(FULL, 2.2), panels=2, alt=ALT)
def bowl(a, b):
    t = np.linspace(0, 2 * np.pi, 200)
    for c, (S, x0), n in zip((a, b), CASES, N):
        c.view(-11, 11, -7.4, 7.4)
        xs = descent(S, x0, 12)
        for x in xs[:5]:
            lev = x @ S @ x / 2
            rx, ry = np.sqrt(2 * lev / S[0, 0]), np.sqrt(2 * lev / S[1, 1])
            c.curve(np.stack([rx * np.cos(t), ry * np.sin(t)], axis=1), color="muted", width=style.CONSTR)
        c.path(xs, color="accent", width=style.VECTOR)
        for x in xs[:8]:
            c.point(x, color="accent", r=1.1)
        c.point((0, 0), color="ink")
        c.caption = rf"ratio {int(S[1, 1])}: {n} steps"
