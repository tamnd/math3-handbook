"""T3, Chapter 12, fig:anrh-littlewood. The rectangle of Littlewood's lemma with three zeros and the cuts to their left."""

from mhb.figlib import FULL, figure

A, B, LOW, TOP = 0.5, 2.0, 0.0, 6.0
ZEROS = [(0.8, 1.3), (1.15, 3.1), (0.65, 4.8)]
assert all(A < b < B and LOW < g < TOP for b, g in ZEROS)
ALT = ("A rectangle with the sides sigma = a, sigma = b, t = T1 and t = T2. Three dots inside are zeros. From each dot a dashed line goes "
       "left to the side sigma = a. Three thin arrows from the right side to the left show how the logarithm is continued, one of them "
       "stops near a dot and the others run over the full width. A brace under one cut marks its length beta minus a.")


@figure("t3-anrh-littlewood", size=(FULL * 0.7, 2.8), aspect="auto", alt=ALT)
def littlewood(c):
    c.polygon([(A, LOW), (B, LOW), (B, TOP), (A, TOP)], color="ink", width=1.0)
    for b, g in ZEROS:
        c.segment((A, g), (b, g), color="accent", dash="dashed", width=1.1)
        c.point((b, g), color="accent", r=2.2)
    c.label(ZEROS[1], r"\rho = \beta + i\gamma", pos="above", size="footnotesize")
    for y, x in ((5.45, A), (2.2, A), (ZEROS[2][1], ZEROS[2][0] + 0.05)):
        c.arrow((B, y), (x + 0.02, y), color="muted", width=0.6)
    c.brace((ZEROS[1][0], 3.0), (A, 3.0), r"\beta - a", size="footnotesize")
    c.label((A, LOW), "a", pos="below", size="footnotesize")
    c.label((B, LOW), "b", pos="below", size="footnotesize")
    c.label((A, LOW), "T_1", pos="left", size="footnotesize")
    c.label((A, TOP), "T_2", pos="left", size="footnotesize")
    c.label((1.55, 5.45), r"\log f", pos="above", size="footnotesize", color="muted")
