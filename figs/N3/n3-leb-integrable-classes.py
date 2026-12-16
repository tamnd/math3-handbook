"""N3, Chapter 13, fig:leb-integrable-classes.

The classes of functions on [0, 1] as nested boxes: the continuous functions, inside the Riemann integrable functions,
inside the Lebesgue integrable functions. Each ring holds the examples of the chapter that belong to it and not to the
inner class: Thomae's function and the step functions; the indicator 1_S of the fat Cantor set, Dirichlet's function
and x^(-1/2) (set to 0 at 0). The function 1/x, set to 0 at 0, lies outside.

The method: the program places the boxes and checks that each box lies inside the next one and that each example
lies in its ring.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

BOXES = {  # name: (x0, y0, x1, y1, colour)
    "cont": (1.2, 1.25, 3.8, 3.55, "series1"),
    "riem": (0.75, 0.75, 6.7, 4.45, "series2"),
    "leb": (0.3, 0.3, 8.6, 5.4, "series3"),
}


def inside(b, c):
    return c[0] < b[0] and c[1] < b[1] and b[2] < c[2] and b[3] < c[3]


assert inside(BOXES["cont"], BOXES["riem"]) and inside(BOXES["riem"], BOXES["leb"])
RIEM_X = (BOXES["cont"][2] + BOXES["riem"][2]) / 2
LEB_X = (BOXES["riem"][2] + BOXES["leb"][2]) / 2
OUT_X = 9.35
assert BOXES["leb"][2] < OUT_X < 10
ALT = ("Three nested rounded boxes. The inner box is labelled continuous and holds sin x and x squared. The middle "
       "box, Riemann integrable, adds Thomae's function and the step functions. The outer box, Lebesgue "
       "integrable, adds the indicator of the fat Cantor set, Dirichlet's function and x to the power -1/2. The "
       "function 1/x stands outside all three boxes.")


@figure("n3-leb-integrable-classes", size=(FULL * 0.75, 2.4), aspect="auto", alt=ALT)
def classes(a):
    a.view(0, 10, 0, 5.7)
    for key in ("leb", "riem", "cont"):
        x0, y0, x1, y1, col = BOXES[key]
        a.rounded_rect(x0, y0, x1, y1, 0.25, color=col, width=0.8, fill=tint(col, 0.86))
    a.text(((1.2 + 3.8) / 2, 3.2), "continuous", size="footnotesize", color="series1")
    a.label(((1.2 + 3.8) / 2, 2.2), r"\sin x,\ x^2", size="footnotesize", pos="center")
    a.text(((0.75 + 6.7) / 2, 4.12), "Riemann integrable", size="footnotesize", color="series2")
    a.text((RIEM_X, 2.85), "Thomae", size="footnotesize", pos="center")
    a.text((RIEM_X, 1.95), "step functions", size="footnotesize", pos="center")
    a.text(((0.3 + 8.6) / 2, 5.07), "Lebesgue integrable", size="footnotesize", color="series3")
    a.label((LEB_X, 3.6), r"\mathbf 1_S", size="footnotesize", pos="center")
    a.text((LEB_X, 2.7), "Dirichlet", size="footnotesize", pos="center")
    a.label((LEB_X, 1.8), r"x^{-1/2}", size="footnotesize", pos="center")
    a.label((OUT_X, 2.7), r"1/x", size="footnotesize", pos="center")
