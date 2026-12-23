"""F9, Chapter 2, fig:cstr-two-cones. The cone of V and the narrow cone of L on the same axis of ordinals."""

from mhb.figlib import FULL, figure, tint

OMEGA, TOP, AT = 1.0, 3.9, 2.6


def v(h):                          # half the width of V at the height h
    return 0.65 * h if h <= OMEGA else 0.65 + 1.0 * (h - OMEGA)


def el(h):                         # half the width of L at the height h
    return 0.65 * h if h <= OMEGA else 0.65 + 0.32 * (h - OMEGA)


HS = [0.1 * k for k in range(40)]
assert all(el(h) == v(h) for h in HS if h <= OMEGA) and all(el(h) < v(h) for h in HS if h > OMEGA)

ALT = ("Two cones that open upward from one point, with a vertical axis of ordinals in the middle. Up to a dashed line at "
       "omega they are the same. Above it the outer cone V is wide and the inner, shaded cone L is narrow. At the "
       "height alpha a line across the figure is marked as L_alpha inside and as V_alpha outside.")


@figure("f9-cstr-two-cones", size=(FULL * 0.8, 2.4), alt=ALT)
def two_cones(c):
    c.polygon([(0, 0), (el(OMEGA), OMEGA), (el(TOP), TOP), (-el(TOP), TOP), (-el(OMEGA), OMEGA)], color=None, width=0,
              fill=tint("accent", 0.88))
    for s in (1, -1):
        c.segment((0, 0), (s * v(OMEGA), OMEGA), color="ink", width=1.0)
        c.segment((s * v(OMEGA), OMEGA), (s * v(TOP), TOP), color="ink", width=1.0)
        c.segment((s * el(OMEGA), OMEGA), (s * el(TOP), TOP), color="accent", width=1.0)
    c.segment((-3.3, OMEGA), (v(OMEGA), OMEGA), color="muted", width=0.6, dash="dashed")
    c.label((-3.3, OMEGA), r"\omega", pos="left", size="footnotesize")
    c.segment((-v(AT), AT), (v(AT), AT), color="ink", width=0.6)
    c.segment((-el(AT), AT), (el(AT), AT), color="accent", width=1.4)
    c.segment((-3.3, AT), (-v(AT), AT), color="muted", width=0.6, dash="dashed")
    c.label((-3.3, AT), r"\alpha", pos="left", size="footnotesize")
    c.label((0.55, AT), r"L_\alpha", pos="above", size="footnotesize", color="accent", gap=3)
    c.label((v(AT), AT), r"V_\alpha", pos="right", size="footnotesize", gap=5)
    c.arrow((0, 0), (0, TOP + 0.45), color="muted", width=0.7)
    c.label((0, TOP + 0.45), r"\mathbf{Ord}", pos="above", size="footnotesize", color="muted", gap=2)
    c.label((-0.7, TOP), r"\mathbf{L}", pos="above", size="footnotesize", color="accent", gap=3)
    c.label((v(TOP) - 0.55, TOP), r"\mathbf{V}", pos="above", size="footnotesize", gap=3)
    c.label((0.85, 0.5), r"V_n = L_n", pos="right", size="footnotesize", gap=2)
