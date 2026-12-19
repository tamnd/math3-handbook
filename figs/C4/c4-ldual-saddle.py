"""C4, Chapter 4, fig:ldual-saddle. Level curves of the Lagrange function near its saddle point.

The Lagrange function of "minimize x^2 + 1 subject to (x - 2)(x - 4) <= 0" is L(x, lam) = x^2 + 1 + lam (x - 2)(x - 4).
For x != 2, 4 the level curve L = c is the graph lam = (c - x^2 - 1) / ((x - 2)(x - 4)). For c = 5 this is
lam = (x + 2)/(4 - x), and the line x = 2 is also on it. The program checks these formulas, the saddle inequalities
L(2, lam) = 5 <= L(x, 2) = 3(x - 2)^2 + 5 on a grid, and that L(x, 2) - 5 = 3(x - 2)^2."""

import numpy as np

from mhb.figlib import WIDE, figure

X0, X1, LMAX = 0.0, 3.6, 5.0
LEVELS = (3, 4, 5, 6, 7)


def L(x, lam):
    return x * x + 1 + lam * (x - 2) * (x - 4)


def level(c):
    return lambda x: (c - x * x - 1) / ((x - 2) * (x - 4))


for x in np.linspace(X0, X1, 181):
    for lam in np.linspace(0, LMAX, 51):
        assert L(2, lam) == 5 <= L(x, 2) + 1e-12
    assert abs(L(x, 2) - 5 - 3 * (x - 2) ** 2) < 1e-12
    if abs(x - 2) > 1e-6:
        assert abs(level(5)(x) - (x + 2) / (4 - x)) < 1e-9
        for c in LEVELS:
            assert abs(L(x, level(c)(x)) - c) < 1e-9
assert level(5)(2.0001) - 2 < 1e-3

ALT = ("Axes x and lambda. Level curves of the Lagrange function. The level 5, in the accent colour, is the vertical "
       "line x = 2 together with a curve that rises from lambda = 0.5 at x = 0 through lambda = 2 at x = 2 to "
       "lambda = 5 at x = 3. They cross at the saddle point (2, 2) and cut the plane into four sectors. The levels 6 "
       "and 7 lie in the upper left and lower right sectors, and the levels 3 and 4 in the lower left and upper right "
       "sectors. A dashed horizontal line at lambda = 2 passes through the saddle point.")


def pieces(f, x0, x1, n=1200):
    """The parts of the graph of f on [x0, x1] with 0 <= f <= LMAX, cut at the edges of the box."""
    xs = np.linspace(x0, x1, n)
    ys = [f(x) for x in xs]
    out, cur = [], []
    for i, (x, y) in enumerate(zip(xs, ys)):
        inside = 0 <= y <= LMAX
        if i > 0:
            xp, yp = xs[i - 1], ys[i - 1]
            for edge in (0.0, LMAX):
                if (yp - edge) * (y - edge) < 0:
                    t = (edge - yp) / (y - yp)
                    cur.append((xp + t * (x - xp), edge))
                    if not inside:
                        out.append(cur)
                        cur = []
        if inside:
            cur.append((x, y))
    if cur:
        out.append(cur)
    return [p for p in out if len(p) > 1]


@figure("c4-ldual-saddle", size=(WIDE, 3.0), aspect="auto", alt=ALT)
def saddle(c):
    c.view(X0 - 0.4, X1 + 0.5, -0.4, LMAX + 0.4)
    c.axes(X0, X1, 0, LMAX, xlabel="x", ylabel="\\lambda", xticks=[1, 2, 3], yticks=[1, 2, 3, 4])
    c.segment((X0, 2), (X1, 2), color="muted", width=0.5, dash="dashed")
    for k in LEVELS:
        if k == 5:
            continue
        for a, b in ((X0, 1.999), (2.001, X1)):
            for piece in pieces(level(k), a, b):
                c.curve(piece, color="ink", width=0.6)
    for piece in pieces(level(5), X0, X1):
        c.curve(piece)
    c.segment((2, 0), (2, LMAX), color="accent", width=1.2)
    c.point((2, 2), label="(2, 2)", pos="below right", size="footnotesize")
    for k, (x, y), pos in ((3, (0.35, level(3)(0.35)), "below"), (4, (1.0, level(4)(1.0)), "below"),
                           (6, (1.69, level(6)(1.69)), "right"), (7, (1.5, level(7)(1.5)), "left"),
                           (5, (3.0, LMAX), "right")):
        c.label((x, y), f"{k}", pos=pos, size="scriptsize", color="accent" if k == 5 else "muted")
