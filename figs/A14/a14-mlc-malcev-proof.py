"""A14, Chapter 8, fig:mlc-malcev-proof. The two paths from x to z in the free algebra on x, y, z: through y, first in
theta = Cg(x, y) and then in phi = Cg(y, z); and through p, first in phi and then in theta. Checked for the group
term p = x - y + z on Z/5: p(x, y, y) = x and p(x, x, y) = y, the identities that the two lower steps give."""

from mhb.figlib import figure


def p(x, y, z):
    return (x - y + z) % 5


assert all(p(x, y, y) == x and p(x, x, y) == y for x in range(5) for y in range(5))

ALT = ("Four points: x bar on the left, z bar on the right, y bar above the middle and p bar below it. Solid arrows "
       "go from x bar to y bar, marked theta equals Cg of x bar and y bar, and from y bar to z bar, marked phi equals "
       "Cg of y bar and z bar. Dashed arrows go from x bar to p bar, marked phi, and from p bar to z bar, marked "
       "theta. Under the lower steps are the identities x approximately p of x, y, y and p of x, x, y "
       "approximately y.")


@figure("a14-mlc-malcev-proof", size=(4.4, 1.7), alt=ALT)
def malcev_proof(c):
    x, y, z, q = (0, 0), (1.8, 0.65), (3.6, 0), (1.8, -0.65)
    c.arrow(x, y, color="series1", label=r"\theta = \operatorname{Cg}(\bar{x}, \bar{y})", pos="above left", at=0.5)
    c.arrow(y, z, color="series2", label=r"\varphi = \operatorname{Cg}(\bar{y}, \bar{z})", pos="above right",
            at=0.5)
    c.arrow(x, q, color="series2", dash="dashed", label=r"\varphi", pos="above right", at=0.5)
    c.arrow(q, z, color="series1", dash="dashed", label=r"\theta", pos="above left", at=0.5)
    c.point(x, label=r"\bar{x}", pos="left", r=1.8)
    c.point(y, label=r"\bar{y}", pos="above", r=1.8)
    c.point(z, label=r"\bar{z}", pos="right", r=1.8)
    c.point(q, label=r"\bar{p}", pos="below", r=1.8)
    c.label((0.55, -0.6), r"x \approx p(x, y, y)", pos="below left", size="scriptsize", color="muted")
    c.label((3.05, -0.6), r"p(x, x, y) \approx y", pos="below right", size="scriptsize", color="muted")
