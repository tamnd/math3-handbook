"""F11, Chapter 1, fig:mltt-sigma. A Σ-type as a family of fibers over a base.

On the left the base A is a line and the fiber above x is a vertical interval of height h(x). The region of all fibers
is the total space, and the pair (a, b) is a point of the fiber above a. The program checks that the point lies in its
fiber and that the first projection sends it to a. On the right the base is Fin(4) and the fiber above x is Fin(x).
The program counts the pairs and checks that there are 0 + 1 + 2 + 3 = 6, and that the marked pair (3, 1) is one of
them.
"""

import numpy as np

from mhb.figlib import FULL, figure

H = 1.9
X0, X1 = 0.25, 2.7                    # the base line of the left panel
BASE_Y, FIB_Y = 0.35, 0.55            # the height of the base and the foot of the fibers


def h(x):
    """The height of the fiber above x."""
    return 0.55 + 0.35 * np.sin(2.2 * x) + 0.12 * x


XS = np.linspace(X0, X1, 120)
assert (h(XS) > 0.1).all() and (FIB_Y + h(XS) < H - 0.15).all()
A = 2.1
B = FIB_Y + 0.6 * h(A)                # the height of the point b in the fiber above a
assert FIB_Y < B < FIB_Y + h(A)
PAIRS = [(x, y) for x in range(4) for y in range(x)]
assert len(PAIRS) == 0 + 1 + 2 + 3 == 6 and (3, 1) in PAIRS
DX, DY = 0.42, 0.28                   # the steps of the grid on the right
RX, RY = 3.3, 0.35                    # the point of the base element 0 on the right
assert X1 + 0.3 < RX - 0.2 and RX + 3 * DX + 0.2 < FULL - 0.5   # the panels fit side by side
ALT = ("Two panels. On the left a horizontal line A, with a shaded region above it whose height changes along the line. "
       "A vertical segment above a point a is the fiber B of a, a dot on it is the pair (a, b), and a dashed arrow "
       "labelled pr 1 goes down from the dot to a. On the right four base points 0, 1, 2, 3 on a line, with 0, 1, 2 "
       "and 3 dots above them, for the fibers Fin of x. The dot for the pair (3, 1) is marked.")


@figure("f11-mltt-sigma", size=(FULL, H), alt=ALT)
def sigma_figure(c):
    c.view(0, FULL, 0, H)
    top = np.stack([XS, FIB_Y + h(XS)], axis=1)
    region = np.vstack([[[X0, FIB_Y]], top, [[X1, FIB_Y]]])
    c.region(region, color="series1")
    c.segment((X0, BASE_Y), (X1, BASE_Y), width=0.8)
    c.label((X1, BASE_Y), "A", pos="right")
    c.segment((A, FIB_Y), (A, FIB_Y + h(A)), color="series1", width=0.9)
    c.label((A + 0.05, FIB_Y + h(A)), "B(a)", pos="above right", color="series1", size="footnotesize")
    c.point((A, B), "(a, b)", pos="left", color="series2")
    c.arrow((A + 0.08, B - 0.05), (A + 0.08, BASE_Y + 0.06), color="muted", width=0.6, dash="dashed")
    c.label((A + 0.08, (B + BASE_Y) / 2 - 0.08), r"\mathrm{pr}_1", pos="right", color="muted", size="footnotesize")
    c.point((A, BASE_Y), "a", pos="below")
    c.text(((X0 + X1) / 2, H - 0.12), r"$\Sigma(x : A)\, B(x)$ over a line", size="footnotesize")
    c.segment((RX - 0.2, RY), (RX + 3 * DX + 0.2, RY), width=0.8)
    for x in range(4):
        c.point((RX + x * DX, RY), str(x), pos="below")
    for x, y in PAIRS:
        marked = (x, y) == (3, 1)
        c.point((RX + x * DX, RY + 0.3 + y * DY), color="series2" if marked else "series1", r=2.2 if marked else 1.7)
    c.label((RX + 3 * DX, RY + 0.3 + DY), "(3, 1)", pos="right", color="series2", size="footnotesize")
    c.text((RX + 1.5 * DX, H - 0.12), r"$\Sigma(x : \mathrm{Fin}(4))\, \mathrm{Fin}(x)$", size="footnotesize")
