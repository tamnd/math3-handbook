"""F9, Chapter 3, fig:gchl-real. A real x in a large stage L_delta, a countable submodel X, and its collapse L_beta.

The heights are ordinals in their order. X contains all heights up to alpha, and few above omega_1.
"""

from mhb.figlib import FULL, figure, tint

OMEGA, ALPHA, W1, DELTA = 0.55, 0.95, 1.85, 3.0
PIECES = [(0.0, ALPHA), (W1, 0.22), (2.3, 0.13), (2.65, 0.13)]
BETA = sum(n for _, n in PIECES)
assert OMEGA < ALPHA < BETA < W1 < DELTA                # L_beta is a countable stage
assert not any(ALPHA < s < W1 for s, _ in PIECES)


def half(h):
    return 0.12 + 0.5 * h


def image(h):
    return sum(n for s, n in PIECES if s < h)


XREAL = 0.24                                   # x sits above omega at both sides, at the same place
assert XREAL < half(OMEGA)

ALT = ("Left, a tall cone L_delta. Its height is above omega_1. A submodel X is shaded: all of the cone up to a height "
       "alpha above omega, and three thin slabs at omega_1 and higher. A dot x lies just above omega. Right, a low cone "
       "L_beta that ends below the dashed line of omega_1, with the same dot x at the same height. A horizontal arrow "
       "leads from x to x.")


@figure("f9-gchl-real", size=(FULL * 0.95, 2.1), alt=ALT)
def real(c):
    left, right = 2.6, 7.7
    c.segment((0.35, W1), (9.6, W1), color="muted", width=0.6, dash="dashed")
    c.segment((0.35, OMEGA), (9.6, OMEGA), color="muted", width=0.6, dash="dashed")
    c.label((0.35, W1), r"\omega_1", pos="left", size="footnotesize")
    c.label((0.35, OMEGA), r"\omega", pos="left", size="footnotesize")
    c.polygon([(left - half(0), 0), (left + half(0), 0), (left + half(DELTA), DELTA), (left - half(DELTA), DELTA)],
              color="ink", width=0.8)
    for s, n in PIECES:
        for x0, h in ((left, s), (right, image(s))):
            c.polygon([(x0 - half(h), h), (x0 + half(h), h), (x0 + half(h + n), h + n), (x0 - half(h + n), h + n)],
                      fill=tint("accent", 0.8), color="accent", width=0.6)
    y = OMEGA + 0.14
    for x0 in (left, right):
        c.point((x0 + XREAL, y), r=2.2, color="ink")
        c.label((x0 + XREAL, y), "x", pos="left", size="footnotesize", gap=4)
    c.arrow((left + XREAL + 0.14, y), (right + XREAL - 0.42, y), color="ink", width=0.8)
    c.label((5.4, y), r"\pi(x) = x", pos="above", size="footnotesize", gap=4)
    c.label((left, W1 + 0.11), "X", pos="center", size="scriptsize")
    c.label((left, DELTA), r"L_\delta", pos="above", size="footnotesize", gap=4)
    c.label((right, BETA), r"L_\beta", pos="above", size="footnotesize", gap=3)
