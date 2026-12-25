"""F9, Chapter 10, fig:msbl-embedding. The embedding j from V into M moves kappa and nothing below it."""

from mhb.figlib import FULL, figure, tint

KAPPA, JK, TOP = 1.7, 2.9, 3.8
MX = 6.0                                          # the axis of M


def v(h):
    return 0.6 * h


def m(h):                                         # M is V up to kappa, and narrower above it
    return v(h) if h <= KAPPA else v(KAPPA) + 0.2 * (h - KAPPA)


assert KAPPA < JK < TOP and m(TOP) < v(TOP)

ALT = ("Two cones that open upward, V on the left and M on the right, each with a vertical axis of ordinals. A dashed line "
       "at the height kappa joins them. Below it the two cones are equal and shaded, and above it M is narrower than V. "
       "Two horizontal arrows below kappa have the mark \"does not move\". An arrow with the name j goes from the "
       "point kappa of V up to the point j(kappa) of M, which is above kappa.")


@figure("f9-msbl-embedding", size=(FULL * 0.78, 2.3), alt=ALT)
def embedding(c):
    for x, wide, name in ((0, v, "V"), (MX, m, "M")):
        c.polygon([(x, 0), (x + wide(KAPPA), KAPPA), (x - wide(KAPPA), KAPPA)], color=None, width=0,
                  fill=tint("accent", 0.88))
        for s in (1, -1):
            c.segment((x, 0), (x + s * wide(KAPPA), KAPPA), color="ink", width=1.0)
            c.segment((x + s * wide(KAPPA), KAPPA), (x + s * wide(TOP), TOP), color="ink", width=1.0)
        c.segment((x, 0), (x, TOP), color="muted", width=0.6)
        c.label((x, TOP), r"\mathbf{V}" if name == "V" else "M", pos="above", size="footnotesize", gap=3)
    c.segment((-v(KAPPA), KAPPA), (MX + m(KAPPA), KAPPA), color="muted", width=0.6, dash="dashed")
    for h in (0.65, 1.15):
        c.arrow((0, h), (MX, h), color="muted", width=0.7)
        c.point((0, h), color="muted", r=1.5)
    c.text((MX / 2, 0.65), "does not move", pos="below", size="scriptsize", color="muted", gap=3)
    c.arrow((0, KAPPA), (MX, JK), color="accent", width=1.2)
    c.label((MX / 2, (KAPPA + JK) / 2), "j", pos="above", size="footnotesize", color="accent", gap=4)
    c.point((0, KAPPA), color="accent", r=2.2)
    c.point((MX, JK), color="accent", r=2.2)
    c.point((MX, KAPPA), color="ink", r=1.8)
    c.label((-v(KAPPA), KAPPA), r"\kappa", pos="left", size="footnotesize", gap=4)
    c.label((MX + m(KAPPA), KAPPA), r"\kappa", pos="right", size="footnotesize", gap=4)
    c.label((MX + m(JK), JK), r"j(\kappa)", pos="right", size="footnotesize", gap=4)
