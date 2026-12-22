"""A9, Chapter 4, fig:kill-perp. The ideal of the scalar matrices of gl_2 and its orthogonal space for tr(xy).

On diag(a, b) and diag(c, d) the form is ac + bd. The program checks that I = diag(1, 1) and h = diag(1, -1) are
orthogonal, and that the matrices diag(a, b) orthogonal to I are those with a + b = 0.
"""

from mhb.figlib import FULL, figure


def plane(c, x0, y0, r, xname, yname):
    """Axes of a plane with its origin at (x0, y0) and half-width r."""
    c.arrow((x0 - r, y0), (x0 + r + 0.1, y0), color="muted", width=0.5)
    c.arrow((x0, y0 - r), (x0, y0 + r + 0.1), color="muted", width=0.5)
    c.label((x0 + r + 0.12, y0), xname, pos="right", size="footnotesize")
    c.label((x0, y0 + r + 0.12), yname, pos="above", size="footnotesize")


def form(x, y):
    return x[0] * y[0] + x[1] * y[1]


I, H = (1, 1), (1, -1)
assert form(I, H) == 0
assert all((form(I, (a, b)) == 0) == (a + b == 0) for a in range(-3, 4) for b in range(-3, 4))

ALT = ("A plane with the axes a and b. A thick line a = b through the origin is named RI and holds the marked point I at "
       "(1, 1). A line a + b = 0 at a right angle to it is named the orthogonal space of RI, and holds the marked point "
       "h at (1, -1).")
U = 0.5


@figure("a9-kill-perp", size=(FULL, 2.0), alt=ALT)
def perp(c):
    plane(c, 0, 0, 0.95, "a", "b")
    r = 0.85
    c.segment((-r, -r), (r, r), color="accent", width=1.4)
    c.segment((-r, r), (r, -r), color="ink", width=1.0)
    c.right_angle((0, 0), I, (-1, 1))
    c.point((U, U), color="accent")
    c.label((U, U), "I", pos="below right", size="footnotesize", gap=3)
    c.point((U, -U), color="ink")
    c.label((U, -U), "h", pos="above right", size="footnotesize", gap=3)
    c.label((r, r), r"\mathbb{R}I", pos="right", color="accent", size="footnotesize")
    c.label((r, -r), r"(\mathbb{R}I)^{\perp} : a + b = 0", pos="right", size="footnotesize")
