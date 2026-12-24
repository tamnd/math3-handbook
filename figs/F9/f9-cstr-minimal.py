"""F9, Chapter 2, fig:cstr-minimal. Three inner models with the same class L inside each."""

from mhb.figlib import FULL, figure, tint

OMEGA, TOP = 0.6, 2.7
SLOPES = {r"N_1": 0.4, r"N_2": 0.27, r"\mathbf{V}": 0.55}     # how fast each model opens above omega
L_SLOPE = 0.14
assert all(L_SLOPE < s for s in SLOPES.values()) and max(SLOPES.values()) == SLOPES[r"\mathbf{V}"]


def half(slope, h):
    return 0.5 * h if h <= OMEGA else 0.5 * OMEGA + slope * (h - OMEGA)


ALT = ("Three cones side by side with the labels N_1, N_2 and V. They have the same height and different widths, and V is "
       "the widest. Each contains the same shaded narrow cone with the label L. Dashed lines at the heights omega and "
       "alpha cross all three.")


@figure("f9-cstr-minimal", size=(FULL * 0.95, 1.95), alt=ALT)
def minimal(c):
    xs = [1.4, 4.4, 7.7]
    for h, s in ((OMEGA, r"\omega"), (1.9, r"\alpha")):
        c.segment((0.0, h), (9.3, h), color="light", width=0.7, dash="dashed")
        c.label((0.0, h), s, pos="left", size="footnotesize", color="muted")
    for x, (name, s) in zip(xs, SLOPES.items()):
        a, b, m = half(L_SLOPE, OMEGA), half(L_SLOPE, TOP), half(s, TOP)
        c.polygon([(x, 0), (x + a, OMEGA), (x + b, TOP), (x - b, TOP), (x - a, OMEGA)], color=None, width=0,
                  fill=tint("accent", 0.85))
        for k in (1, -1):
            c.segment((x, 0), (x + k * a, OMEGA), color="ink", width=0.9)
            c.segment((x + k * a, OMEGA), (x + k * m, TOP), color="ink", width=0.9)
            c.segment((x + k * a, OMEGA), (x + k * b, TOP), color="accent", width=0.9)
        c.label((x, 2.35), r"\mathbf{L}", pos="center", size="footnotesize", color="accent")
        c.label((x, TOP), name, pos="above", size="footnotesize", gap=4)
        w = half(L_SLOPE, 1.9)
        c.segment((x - w, 1.9), (x + w, 1.9), color="accent", width=1.3)
        c.label((x, 1.9), r"L_\alpha", pos="below", size="scriptsize", color="accent", gap=2)
