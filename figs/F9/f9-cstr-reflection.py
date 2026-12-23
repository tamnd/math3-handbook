"""F9, Chapter 2, fig:cstr-reflection. The stages beta_0 < beta_1 < ... that collect witnesses, and their union L_beta."""

from mhb.figlib import FULL, figure, tint

LEVELS = [0.9, 1.7, 2.4, 3.0]                # the heights of beta_0, ..., beta_3
TOP, END = 3.75, 4.35                        # the height of beta, and the end of the picture


def w(h):
    return 0.35 + 0.72 * h


PAIRS = [((-0.4, 0.5), (0.35, 1.35)), ((0.95, 1.4), (-0.55, 2.1)), ((-1.35, 2.1), (0.5, 2.72)),
         ((1.5, 2.6), (-0.5, 3.35))]


def stage(p):
    return next(i for i, h in enumerate(LEVELS + [TOP]) if p[1] < h)


assert all(stage(b) == stage(a) + 1 for a, b in PAIRS) and all(abs(p[0]) < w(p[1]) for q in PAIRS for p in q)

ALT = ("A cone with horizontal lines at the heights beta_0, beta_1, beta_2 and beta_3 and a thick line at beta above them. "
       "Four arrows go from a hollow dot a to a filled dot, its witness b. Each arrow starts below one line and ends "
       "below the next line. All dots lie below the line of beta, and the cone goes on above it.")


@figure("f9-cstr-reflection", size=(FULL * 0.85, 2.5), alt=ALT)
def reflection(c):
    c.polygon([(-w(0.15), 0.15), (w(0.15), 0.15), (w(TOP), TOP), (-w(TOP), TOP)], color=None, width=0,
              fill=tint("accent", 0.93))
    for s in (1, -1):
        c.segment((s * w(0.15), 0.15), (s * w(END), END), color="ink", width=0.9)
    for i, h in enumerate(LEVELS):
        c.segment((-w(h), h), (w(h), h), color="muted", width=0.6)
        c.label((w(h), h), rf"L_{{\beta_{i}}}", pos="right", size="footnotesize", gap=5)
    c.segment((-w(TOP), TOP), (w(TOP), TOP), color="accent", width=1.4)
    c.label((w(TOP), TOP), r"L_\beta = \bigcup_n L_{\beta_n}", pos="right", size="footnotesize", color="accent", gap=5)
    c.label((0, 3.55), r"\vdots", pos="center", size="scriptsize", color="muted")
    for i, (a, b) in enumerate(PAIRS):
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = (dx * dx + dy * dy) ** 0.5
        t = 0.1 / d
        c.arrow((a[0] + t * dx, a[1] + t * dy), (b[0] - t * dx, b[1] - t * dy), color="accent", width=0.8)
        c.point(a, r=2.1, hollow=True)
        c.point(b, r=2.1, color="accent")
        if i == 0:
            c.label(a, "a", pos="left", size="footnotesize", gap=4)
            c.label(b, "b", pos="right", size="footnotesize", color="accent", gap=4)
    c.label((-w(END) - 0.1, END - 0.15), r"\mathbf{L}", pos="left", size="footnotesize")
    c.label((-2.0, 0.55), r"\psi(b, a)", pos="center", size="footnotesize", color="muted")
