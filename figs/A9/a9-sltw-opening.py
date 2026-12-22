"""A9, Chapter 2, fig:sltw-opening. The monomials of degree 3 with the coefficients of e and f."""

from mhb.figlib import FULL, figure

M = 3
# e = x d/dy and f = y d/dx on x^(M-i) y^i; the bracket ef - fe must be the eigenvalue M - 2i of h.
E = [i for i in range(M + 1)]          # e lowers i by one
F = [M - i for i in range(M + 1)]      # f raises i by one
H = [M - 2 * i for i in range(M + 1)]
for i in range(M + 1):
    ef = F[i] * E[i + 1] if i < M else 0
    fe = E[i] * F[i - 1] if i > 0 else 0
    assert ef - fe == H[i]
assert (E, F, H) == ([0, 1, 2, 3], [3, 2, 1, 0], [3, 1, -1, -3])

NAMES = ["x^3", "x^2 y", "x y^2", "y^3"]
STEP = 2.0
ALT = ("The monomials x^3, x^2 y, x y^2, y^3 in a row, with the h-eigenvalues 3, 1, -1, -3 below. "
       "Arrows of f to the right have the coefficients 3, 2, 1, and arrows of e to the left have 1, 2, 3.")


def arc(x0, x1, y, bend):
    return [(x0 + (x1 - x0) * t / 12, y + bend * 4 * (t / 12) * (1 - t / 12)) for t in range(13)]


@figure("a9-sltw-opening", size=(FULL, 1.6), alt=ALT)
def opening(c):
    for i, name in enumerate(NAMES):
        x = i * STEP
        c.label((x, 0), name, pos="center")
        c.label((x, -1.1), str(H[i]), pos="center", size="footnotesize", color="muted")
        if i < M:
            c.path(arc(x + 0.25, x + STEP - 0.25, 0.25, 0.28), color="accent", width=0.8, arrow="->", smooth=True)
            c.label((x + STEP / 2, 0.78), str(F[i]), pos="center", size="footnotesize", color="accent")
            c.path(arc(x + STEP - 0.25, x + 0.25, -0.25, -0.28), color="ink", width=0.8, arrow="->", smooth=True)
            c.label((x + STEP / 2, -0.78), str(E[i + 1]), pos="center", size="footnotesize")
    c.label((-0.9, 0.55), "f", pos="center", color="accent")
    c.label((-0.9, -0.55), "e", pos="center")
    c.label((-0.9, -1.1), "h", pos="center", color="muted")
