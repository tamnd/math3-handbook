"""N10, Chapter 4, fig:sst-persistence. Fixed points of a family move continuously where they are hyperbolic.

The family f_mu(x) = x + 0.2 (mu + x - x^3) has the fixed points x with mu = x^3 - x, and f_mu'(x) = 1 + 0.2 (1 -
3x^2), so a fixed point is hyperbolic unless x = +-1/sqrt(3), where mu = -+2/(3 sqrt 3). The program follows each
hyperbolic fixed point in mu by the contraction Phi(x) = x - (a - 1)^{-1} (f_mu(x) - x) of thm:sst-persistence,
started from the fixed point at the previous mu with a = f'(p) at the previous point, and checks that the result
lies on the cubic mu = x^3 - x, which it draws, and that its derivative is p'(mu) = 1/(3p^2 - 1) (exr:sst-persistence-family). It
checks that the fixed points with 1/sqrt(3) < |x| <= 1.45 attract and those with |x| < 1/sqrt(3) repel. (At
|x| = sqrt(11/3), outside the drawn range, f' = -1 and the fixed points stop attracting.) It draws the cubic in the
(mu, x)-plane: attracting (accent), repelling (dashed), the two folds where they collide (hollow dots), and dashed
verticals at the fold values mu = -+2/(3 sqrt 3).
"""

import math

from mhb.figlib import figure, style
from n10tick import halo_ticks

R = 1 / math.sqrt(3)
MF = 2 / (3 * math.sqrt(3))


def f(mu, x):
    return x + 0.2 * (mu + x - x ** 3)


def df(x):
    return 1 + 0.2 * (1 - 3 * x * x)


def follow(x, mu0, mu1, n):
    """Follow the fixed point x of f_{mu0} to mu1 in n steps, by the contraction of the proof."""
    out = [(mu0, x)]
    for k in range(1, n + 1):
        mu = mu0 + (mu1 - mu0) * k / n
        a = df(x)
        for _ in range(60):
            x = x - (f(mu, x) - x) / (a - 1)
        assert abs(mu - (x ** 3 - x)) < 1e-12
        out.append((mu, x))
    return out


# the upper branch from x = 1.45 at mu = 1.45^3 - 1.45 down to near the fold, and back up
up = follow(1.45, 1.45 ** 3 - 1.45, -MF + 0.01, 400)
low = [(-m, -x) for m, x in up]
mid = follow(0.0, 0.0, MF - 0.01, 200)
mid = [(-m, -x) for m, x in reversed(mid)] + mid[1:]
for m, x in up:
    assert x > R and abs(df(x)) < 1
for m, x in mid:
    assert abs(x) < R and df(x) > 1
# the derivative of the branch is 1/(3x^2 - 1)
for (m0, x0), (m1, x1) in zip(up[100:110], up[101:111]):
    xm = (x0 + x1) / 2
    assert abs((x1 - x0) / (m1 - m0) - 1 / (3 * xm * xm - 1)) < 1e-3
# at mu = 0 there are three fixed points, at mu = 0.6 only one
assert sum(1 for x in (-1, 0, 1) if abs(f(0, x) - x) < 1e-12) == 3
roots = [x / 1000 for x in range(-2000, 2000) if (f(0.6, x / 1000) - x / 1000) * (f(0.6, (x + 1) / 1000) - (x + 1) / 1000) <= 0]
assert len(roots) == 1

ALT = ("A cubic curve in the plane of the parameter mu (across) and the fixed point x (up). The upper and lower "
       "branches, drawn solid in the accent colour, are attracting fixed points; the middle branch, dashed, is "
       "repelling. The middle branch meets the upper one at a fold near mu = -0.385 and the lower one at a fold "
       "near mu = 0.385, marked by hollow dots.")


@figure("n10-sst-persistence", size=(3.3, 2.5), aspect="auto", alt=ALT)
def persistence(c):
    c.axes(-1.25, 1.25, -1.45, 1.45, xlabel=r"\mu", ylabel="x", xticks=[-1, 1], yticks=[-1, 1], over=0.1)
    c.segment((-MF, -1.45), (-MF, 1.45), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((MF, -1.45), (MF, 1.45), color="muted", width=style.CONSTR, dash="dashed")
    # the cubic itself, on which the followed points lie
    def arc(a, b):
        return [(x ** 3 - x, x) for x in (a + (b - a) * k / 200 for k in range(201)) if abs(x ** 3 - x) <= 1.25]

    c.path(arc(R, 1.45), color="accent", width=style.CURVE)
    c.path(arc(-1.45, -R), color="accent", width=style.CURVE)
    c.path(arc(-R, R), color="ink", width=style.VECTOR, dash="dashed")
    c.point((-MF, R), r=1.7, hollow=True)
    c.point((MF, -R), r=1.7, hollow=True)
    halo_ticks(c, moves={"y:1": "above left", "y:-1": "below right"})
