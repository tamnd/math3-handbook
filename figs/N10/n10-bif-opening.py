"""N10, Chapter 5, fig:bif-opening. Four bifurcation diagrams in the (mu, x)-plane.

(a) The fold of x' = mu - x^2: the equilibria +-sqrt(mu), with the eigenvalue -2x, so +sqrt(mu) attracts and
-sqrt(mu) repels. (b) The transcritical bifurcation of x' = mu x - x^2: the lines x = 0 (eigenvalue mu) and x = mu
(eigenvalue -mu). (c) The pitchfork of x' = mu x - x^3: x = 0 (eigenvalue mu) and +-sqrt(mu) (eigenvalue -2 mu). (d)
The flip of the logistic map at mu = 3: the fixed point 1 - 1/mu with multiplier 2 - mu, and the 2-cycle with
multiplier 4 + 2 mu - mu^2 (ex:orb-logistic-two-cycle), which attracts for 3 < mu < 1 + sqrt 6. The program checks
each stability claim at sample points, and checks the 2-cycle against the map.
"""

import math

from mhb.figlib import FULL, figure, style

from n10bif import logistic_two_cycle, sample

M = 1.0
# (a) fold, (b) transcritical, (c) pitchfork: check the sign of the eigenvalue on each drawn branch
for mu in (0.2, 0.5, 0.9):
    r = math.sqrt(mu)
    assert -2 * r < 0 < 2 * r                      # +sqrt(mu) attracts, -sqrt(mu) repels for the fold
    assert mu - 2 * mu < 0 and mu - 2 * r * r < 0  # x = mu (transcritical) and +-sqrt(mu) (pitchfork) attract
# (d) the logistic flip
for mu in (3.05, 3.2, 3.4):
    p, q = logistic_two_cycle(mu)
    f = lambda x: mu * x * (1 - x)
    assert abs(f(p) - q) < 1e-12 and abs(f(q) - p) < 1e-12
    m = mu * (1 - 2 * p) * mu * (1 - 2 * q)
    assert abs(m - (4 + 2 * mu - mu * mu)) < 1e-12 and abs(m) < 1
for mu in (2.6, 2.9):
    assert abs(2 - mu) < 1
assert abs(2 - 3.2) > 1
L0, L1 = 2.6, 3.44
assert L1 < 1 + math.sqrt(6)

ALT = ("Four small bifurcation diagrams, parameter across and state up. (a) A parabola opening to the right, solid "
       "on its upper half and dashed on its lower half. (b) Two crossing lines, the horizontal axis and the "
       "diagonal, each solid on one side of the crossing and dashed on the other. (c) The horizontal axis solid "
       "on the left and dashed on the right, with a solid parabola opening to the right. (d) A curve of fixed "
       "points of the logistic map, solid up to mu = 3 and dashed after, with two solid branches of a 2-cycle "
       "splitting from it at mu = 3.")


def box(c, x0, x1, y0, y1, xt, yt):
    c.view(x0, x1 + 0.12 * (x1 - x0), y0, y1 + 0.12 * (y1 - y0))
    c.axes(x0, x1, y0, y1, xlabel=r"\mu", ylabel="x", xticks=xt, yticks=yt, zero="", over=0.06 * (x1 - x0),
           origin=(xt[0] if xt and x0 > 0 else 0, 0))


@figure("n10-bif-opening", size=(FULL, 1.85), panels=4, share=False, aspect="auto", alt=ALT)
def opening(a, b, c, d):
    acc = dict(color="accent", width=style.CURVE)
    rep = dict(color="ink", width=style.VECTOR, dash="dashed")
    box(a, -M, M, -M, M, (), ())
    a.path([(y * y, y) for y in (k / 100 for k in range(0, 101))], **acc)
    a.path([(y * y, y) for y in (-k / 100 for k in range(0, 101))], **rep)
    a.point((0, 0), r=1.6, hollow=True)
    box(b, -M, M, -M, M, (), ())
    b.path([(-M, 0), (0, 0)], **acc)
    b.path([(0, 0), (M, 0)], **rep)
    b.path([(0, 0), (M, M)], **acc)
    b.path([(-M, -M), (0, 0)], **rep)
    box(c, -M, M, -M, M, (), ())
    c.path([(-M, 0), (0, 0)], **acc)
    c.path([(0, 0), (M, 0)], **rep)
    c.path([(y * y, y) for y in (k / 100 for k in range(-100, 101))], **acc)
    d.view(L0, L1 + 0.1, 0.35, 1.0)
    d.axes(L0, L1, 0.4, 0.92, xlabel=r"\mu", ylabel="x", xticks=(3,), yticks=(), zero="", over=0.05,
           origin=(L0, 0.4))
    d.path(sample(lambda m: 1 - 1 / m, L0, 3), **acc)
    d.path(sample(lambda m: 1 - 1 / m, 3, L1), **rep)
    d.path(sample(lambda m: logistic_two_cycle(m)[0], 3, L1), **acc)
    d.path(sample(lambda m: logistic_two_cycle(m)[1], 3, L1), **acc)
    d.point((3, 2 / 3), r=1.6, hollow=True)
    a.caption = "fold"
    b.caption = "transcritical"
    c.caption = "pitchfork"
    d.caption = "flip"
