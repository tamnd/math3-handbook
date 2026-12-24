"""G17, Chapter 8, fig:kazh-torus.

The double sectors E_+ and E_- in the square |x|, |y| < 1/4 of the torus, the images of E_+ under u and l, and the
images of E_- under the inverse matrices. The program computes the corners of the images and checks on a grid of points
that the images are disjoint and stay in W_+ and in W_-.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

Q = Fraction(1, 4)
PLUS = [(0, 0), (Q, 0), (Q, Q), (0, Q)]                # one half of E_+; the other half is its negative
MINUS = [(0, 0), (-Q, 0), (-Q, Q), (0, Q)]


def u(p):
    return (p[0] + p[1], p[1])


def l(p):
    return (p[0], p[0] + p[1])


def ui(p):
    return (p[0] - p[1], p[1])


def li(p):
    return (p[0], p[1] - p[0])


def plus(p):
    x, y = p
    return (x > 0 and y >= 0) or (x < 0 and y <= 0)


def minus(p):
    x, y = p
    return (x <= 0 and y > 0) or (x >= 0 and y < 0)


GRID = [(Fraction(i, 80), Fraction(j, 80)) for i in range(-19, 20) for j in range(-19, 20) if i or j]
for inside, f, g in ((plus, u, l), (minus, ui, li)):
    part = [p for p in GRID if inside(p)]
    first, second = {f(p) for p in part}, {g(p) for p in part}
    assert not first & second and all(inside(p) for p in first | second)
    assert all(abs(t) < Fraction(1, 2) for p in first | second for t in p)
assert all(plus(p) != minus(p) for p in GRID)
ALT = ("Three panels, each with a dashed square of side 1 and a square Q of side one half in its middle. (a) The "
       "first and third quadrant of Q are strongly shaded and have the label E plus, the other two quadrants are "
       "weakly shaded and have the label E minus. (b) Four parallelograms in the first and third quadrant, two for "
       "each of the matrices u and l, that meet only along the diagonal. (c) The same picture for the inverse "
       "matrices in the second and fourth quadrant.")


def middle(pts):
    return (float(sum(x for x, _ in pts)) / 4, float(sum(y for _, y in pts)) / 4)


def both(c, pts, k):
    for s in (1, -1):
        c.path([(float(s * x), float(s * y)) for x, y in pts], closed=True, color="accent", width=0.7,
               fill=tint("accent", k))


@figure("g17-kazh-torus", size=(FULL, 1.95), panels=3, alt=ALT)
def torus(a, b, d):
    for c in (a, b, d):
        c.view(-0.53, 0.53, -0.53, 0.53)
        c.path([(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)], closed=True, color="muted", width=0.7,
               dash="dashed")
    both(a, PLUS, 0.6)
    both(a, MINUS, 0.9)
    for pts, name in ((PLUS, "E_+"), (MINUS, "E_-")):
        x, y = middle(pts)
        for s in (1, -1):
            a.label((s * x, s * y), name, pos="center", gap=0)
    for c, pts, f, g, names in ((b, PLUS, u, l, ("uE_+", "lE_+")), (d, MINUS, ui, li, ("u^{-1}E_-", "l^{-1}E_-"))):
        for h, k in ((f, 0.6), (g, 0.9)):
            both(c, [h(p) for p in pts], k)
        s = 1 if c is b else -1
        c.label((0.38 * s, 0), names[0], pos="below", gap=4, size="footnotesize")
        c.label((0.13 * s, 0.38), names[1], pos="left" if c is b else "right", gap=4, size="footnotesize")
        c.path([(-0.25, -0.25), (0.25, -0.25), (0.25, 0.25), (-0.25, 0.25)], closed=True, color="ink", width=0.6)
        c.label((0.25 * s, -0.25), "Q", pos="below", size="footnotesize")
        c.point((0, 0), r=1.6)
    a.point((0, 0), r=1.6)
