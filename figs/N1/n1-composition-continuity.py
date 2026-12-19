"""N1, Chapter 5, fig:cont-composition. Why a composition of continuous functions is continuous.

Three number lines for x, for g(x) and for f(g(x)). Given the target interval of half-width epsilon around f(g(a)),
continuity of f at b = g(a) gives an interval of half-width eta around b, and continuity of g at a gives an interval
of half-width delta around a that g maps into it. The example is g(x) = 2x and f(y) = y + 1 with a = 1, epsilon = 0.6,
so eta = 0.6 and delta = 0.3; the program checks that the images of the end points land inside the next interval.
"""

from mhb.figlib import WIDE, figure, style

A = 1.0
EPS = 0.6
ETA = EPS
DELTA = ETA / 2


def g(x):
    return 2 * x


def f(y):
    return y + 1


B, C = g(A), f(g(A))
assert abs(g(A + DELTA) - B) <= ETA + 1e-12 and abs(f(B + ETA) - C) <= EPS + 1e-12

ROWS = [(2.0, A, DELTA, r"x", r"a", r"\delta"), (1.0, B, ETA, r"g(x)", r"b = g(a)", r"\eta"),
        (0.0, C, EPS, r"f(g(x))", r"f(b)", r"\varepsilon")]


@figure("n1-composition-continuity", size=(WIDE, 2.2), aspect="auto", alt="Three horizontal lines, each with a shaded interval around a marked point; arrows labelled g and f carry each interval into the next one.")
def composition(c):
    for y, m, r, name, lab, rad in ROWS:
        c.segment((-0.3, y), (4.6, y), color="ink", width=style.AXIS)
        c.region([(m - r, y - 0.09), (m + r, y - 0.09), (m + r, y + 0.09), (m - r, y + 0.09)], color="accent", k=0.7)
        c.point((m, y), r=1.5)
        c.label((m, y), lab, pos="below", size="footnotesize", gap=4)
        c.label((4.6, y), name, pos="right", size="footnotesize")
        c.brace((m, y + 0.12), (m + r, y + 0.12), rad, size="footnotesize")
    c.arrow((A + DELTA, 1.85), (B + ETA * 0.5, 1.15), color="muted", width=style.CTRL)
    c.label((1.75, 1.5), "g", pos="right", size="footnotesize")
    c.arrow((B + ETA * 0.5, 0.85), (C + EPS * 0.5, 0.15), color="muted", width=style.CTRL)
    c.label((2.75, 0.5), "f", pos="right", size="footnotesize")
