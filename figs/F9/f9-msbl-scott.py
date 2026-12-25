"""F9, Chapter 10, fig:msbl-scott. If V = L, then M = V, and two different ordinals are the least measurable one."""

from mhb.figlib import FULL, figure

KAPPA, JK, TOP = 1.0, 2.2, 3.0
MX = 4.2
assert KAPPA < JK < TOP

ALT = ("Two vertical axes of ordinals, V on the left and M on the right, with the words \"the same class\" between their "
       "tops. On the left axis the point kappa has the words \"least measurable cardinal\". On the right axis the higher "
       "point j(kappa) has the same words. An arrow with the name j goes from kappa up to j(kappa). A dashed horizontal line "
       "from kappa and one from j(kappa) go to the other axis.")


@figure("f9-msbl-scott", size=(FULL * 0.95, 1.9), alt=ALT)
def scott(c):
    for x in (0, MX):
        c.arrow((x, 0), (x, TOP), color="ink", width=0.9)
    c.label((0, TOP), r"\mathbf{V} = \mathbf{L}", pos="above", size="footnotesize", gap=3)
    c.label((MX, TOP), "M", pos="above", size="footnotesize", gap=3)
    c.text((MX / 2, TOP), "the same class", pos="center", size="footnotesize")
    for h in (KAPPA, JK):
        c.segment((0, h), (MX, h), color="muted", width=0.6, dash="dashed")
    c.arrow((0, KAPPA), (MX, JK), color="accent", width=1.2)
    c.label((MX / 2, (KAPPA + JK) / 2), "j", pos="above left", size="footnotesize", color="accent", gap=3)
    c.point((0, KAPPA), color="accent", r=2.3)
    c.point((MX, JK), color="accent", r=2.3)
    c.label((MX, KAPPA), r"\kappa", pos="right", size="footnotesize", gap=5)
    c.label((0, JK), r"j(\kappa)", pos="left", size="footnotesize", gap=5)
    c.label((0, KAPPA + 0.2), r"\kappa", pos="left", size="footnotesize", gap=5)
    c.text((0, KAPPA - 0.2), "least measurable cardinal", pos="left", size="footnotesize", gap=5)
    c.label((MX, JK + 0.2), r"j(\kappa)", pos="right", size="footnotesize", gap=5)
    c.text((MX, JK - 0.2), "least measurable cardinal", pos="right", size="footnotesize", gap=5)
