"""G14, Chapter 6, fig:rrcv-genus-four. A curve of bidegree (3, 3) on the hyperboloid x^2 + y^2 - z^2 = 1.

The point (a, b) of P^1 x P^1 (two angles modulo pi) goes to the point of the hyperboloid with the angle a + b and the
height z = tan(a - b). The curve is sin 3(a - b) + E cos 3(a + b) = 0. For |E| < 1 each line of a family meets it in
three real points, one between each two extrema of the sine. The program checks that the curve is smooth of genus 4.
"""

import numpy as np

from mhb.figlib import FULL, figure

E, ZMAX, Q = 0.35, 2.6, 0.62       # Q is the scale of z in the picture (the surface stays a quadric)


def value(a, b):
    return np.sin(3 * (a - b)) + E * np.cos(3 * (a + b))


# With x = exp(2ia) and y = exp(2ib) the equation is A(x^3 - y^3) + B(x^3 y^3 + 1) = 0 with A = 1/(2i) and B = E/2.
A, B = 1 / 2j, E / 2
for p, q in ((0.3, 0.8), (1.0, -0.4)):
    x3, y3 = np.exp(6j * p), np.exp(6j * q)
    assert np.isclose(abs(A * (x3 - y3) + B * (x3 * y3 + 1)), abs(value(p, q)))
# So y^3 = -(A x^3 + B)/(B x^3 - A), a triple cover of the x-line. It has one point over each of the six simple zeros of
# numerator and denominator, so 2g - 2 = 3(-2) + 6 * 2 and g = 4, the arithmetic genus of a curve of bidegree (3, 3).
# So the curve is smooth.
BRANCH = np.concatenate([np.roots([A, 0, 0, B]), np.roots([B, 0, 0, -A])])
assert len(BRANCH) == 6 and min(abs(p - q) for i, p in enumerate(BRANCH) for q in BRANCH[:i]) > 0.1


def space(theta, h):
    r = np.sqrt(1 + h * h)
    return np.array([r * np.cos(theta), r * np.sin(theta), h])


EL = np.radians(17)
EYE = np.array([0, -np.cos(EL), np.sin(EL)])       # the direction to the reader, for the scaled surface


def flat(p):
    return (p[0], p[1] * np.sin(EL) + Q * p[2] * np.cos(EL))


def hidden(p):
    """Whether the ray from p to the reader meets the surface again below the height ZMAX."""
    d = np.array([EYE[0], EYE[1], EYE[2] / Q])
    m = np.array([1, 1, -1])
    s = -2 * (m * p * d).sum() / (m * d * d).sum()
    return s > 1e-6 and abs(p[2] + s * d[2]) <= ZMAX


def draw(c, pts, color, width):
    run, state = [], None
    for p in pts + [None]:
        h = None if p is None else hidden(p)
        if h != state and run:
            if p is not None:
                run.append(flat(p))
            if state:
                c.polyline(run, color=color, width=0.55 * width, dash="dotted")
            else:
                c.polyline(run, color=color, width=width)
            run = []
        state = h
        if p is not None:
            run.append(flat(p))


def branch(k):
    """The heights of one of the three rings, over all angles theta = a + b."""
    out = []
    for th in np.linspace(0, 2 * np.pi, 361):
        d = (k * np.pi + (-1) ** (k + 1) * np.arcsin(E * np.cos(3 * th))) / 3
        assert abs(np.sin(3 * d) + E * np.cos(3 * th)) < 1e-12
        out.append(space(th, np.tan(d)))
    return out


def ruling(family, a):
    """The points of one line in the space, and the three points of the curve on it."""
    f = (lambda b: (a + b, np.tan(a - b))) if family == 1 else (lambda b: (a + b, np.tan(b - a)))
    w = np.arctan(ZMAX)
    pts = [space(*f(b)) for b in np.arctan(np.linspace(-ZMAX, ZMAX, 41)) + a]
    g = (lambda b: value(a, b)) if family == 1 else (lambda b: value(b, a))
    grid = np.linspace(a - np.pi / 2, a + np.pi / 2, 2001) + 1.234e-4
    found = []
    for u, v in zip(grid, grid[1:]):
        if g(u) * g(v) < 0:
            for _ in range(50):
                m = (u + v) / 2
                u, v = (m, v) if g(u) * g(m) > 0 else (u, m)
            found.append(space(*f(u)))
    assert len(found) == 3 and all(abs(p[2]) < np.tan(w) for p in found)
    return pts, found


ALT = ("A hyperboloid with a net of light lines. The curve has three closed parts that run around it, one near the "
       "top, one near the middle and one near the bottom. One line of each family is drawn in color, and each of these two lines has three "
       "marked points on the curve.")


@figure("g14-rrcv-genus-four", size=(4.6, 3.1), alt=ALT)
def quadric(c):
    for k in range(12):
        for fam in (1, 2):
            pts, _ = ruling(fam, k * np.pi / 12)
            seen = [flat(p) for p in pts if not hidden(p)]      # on a line the hidden part is one end
            if len(seen) > 1:
                c.polyline([seen[0], seen[-1]], color="light", width=0.7)
    for h in (-ZMAX, ZMAX):
        draw(c, [space(t, h) for t in np.linspace(0, 2 * np.pi, 145)], "muted", 0.8)
    for k in (-1, 0, 1):
        draw(c, branch(k), "series1", 1.4)
    for fam, a, col, name in ((1, 1.89, "series2", r"\ell"), (2, 2.79, "series3", r"\ell'")):
        pts, found = ruling(fam, a)
        draw(c, pts, col, 1.3)
        for p in found:
            c.point(flat(p), color=col, r=2.8)
        c.label(flat(min(pts, key=lambda p: p[2])), name, pos="below", size="small", color=col)
