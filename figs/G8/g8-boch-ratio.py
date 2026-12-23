"""G8, Chapter 12, fig:boch-ratio.

The first eigenvalue and the bound nk of @ex:boch-five for S^2 (2 and 2), RP^2 (6 and 2), RP^3 (8 and 3), S^2 x S^2 (2 and 4/3) and
CP^2 (12 and 8). The program computes the numbers from l(l + n - 1) for S^n, the even l for RP^n, l = 2 on S^5 for CP^2, and the bound
from the least number r with Ric >= r, as n r/(n - 1).
"""

from g8rcurkit import Plot
from mhb.figlib import WIDE, figure


def sphere(n, l):
    return l * (l + n - 1)


LIST = [("S^2", sphere(2, 1), 2, 1), (r"\mathbb{R}P^2", sphere(2, 2), 2, 1), (r"\mathbb{R}P^3", sphere(3, 2), 3, 2),
        (r"S^2 \times S^2", sphere(2, 1), 4, 1), (r"\mathbb{C}P^2", sphere(5, 2), 4, 6)]
VALUES = [(lam, n * r / (n - 1)) for _, lam, n, r in LIST]
for (lam, nk), want in zip(VALUES, ((2, 2), (6, 2), (8, 3), (2, 4 / 3), (12, 8))):
    assert lam == want[0] and abs(nk - want[1]) < 1e-12 and lam >= nk
ALT = "Five columns with a full and an open circle for each space. They fall together for the sphere. For the other spaces the full circle is higher."


@figure("g8-boch-ratio", size=(WIDE, 2.3), alt=ALT)
def picture(ax):
    p = Plot(ax, (0.4, 5.6), (0, 13), yticks=[(k, str(k)) for k in (2, 4, 6, 8, 10, 12)], W=4.6, H=2.4)
    for k, ((name, *_), (lam, nk)) in enumerate(zip(LIST, VALUES), 1):
        p.path([(k, nk), (k, lam)], color="muted", width=0.7)
        p.dot((k, lam), color="accent", r=2.2)
        p.dot((k, nk), color="accent", hollow=True, r=3.4 if lam == nk else 2.2)
        ax.label((p.x(k), -0.26), name, pos="center", size="footnotesize")
    p.label((5, 12), r"\lambda_1", pos="right", gap=5)
    p.label((5, 8), "nk", pos="right", gap=5)
