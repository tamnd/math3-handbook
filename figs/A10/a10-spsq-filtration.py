"""A10, Chapter 8, fig:spsq-filtration. The diagonal of H^3 on a limit page, and the layers of the filtration of H^3."""

from mhb.figlib import FULL, figure

DIAG = [(p, 3 - p) for p in range(4)]
assert all(p + q == 3 for p, q in DIAG)

ALT = ("On the left a grid of places with p and q from 0 to 3. The four places (0, 3), (1, 2), (2, 1) and (3, 0) are "
       "colored. On the right a vertical bar with four parts, one for each colored place at the same height. From top to "
       "bottom they are E infinity at (0, 3), (1, 2), (2, 1) and (3, 0). Marks at the right side of the bar show the "
       "filtration: F 3 is the lowest part, F 2 the lowest two, F 1 the lowest three, and F 0 is the whole bar.")


@figure("a10-spsq-filtration", size=(FULL, 2.6), alt=ALT)
def filtration(c):
    S = 1.2
    c.segment((-0.3, 3.3), (S * 3 + 0.35, -0.3), color="light", width=1.0)
    for p, q in DIAG:
        c.segment((S * p + 0.15, q), (5.4, q), color="muted", width=0.5, dash="dashed")
    for p in range(4):
        for q in range(4):
            on = (p, q) in DIAG
            c.point((S * p, q), r=2.6 if on else 1.4, color="accent" if on else "muted")
        c.label((S * p, -0.6), str(p), pos="center", size="footnotesize")
        c.label((-0.7, p), str(p), pos="center", size="footnotesize")
    c.label((S * 3 + 0.6, -0.6), "p", pos="center")
    c.label((-0.7, 3.6), "q", pos="center")
    for p, q in DIAG:
        lo, hi = q - 0.5, q + 0.5
        c.region([(5.4, lo), (7.4, lo), (7.4, hi), (5.4, hi)], k=0.55 + 0.1 * p)
        c.polygon([(5.4, lo), (7.4, lo), (7.4, hi), (5.4, hi)], width=0.7)
        c.label((6.4, q), rf"E_\infty^{{{p},{q}}}", pos="center", size="small")
        c.segment((7.4, hi), (7.7, hi), color="ink", width=0.7)
        c.label((7.75, hi), f"F^{p}H^3" + (" = H^3" if p == 0 else ""), pos="right", size="footnotesize")
    c.segment((7.4, -0.5), (7.7, -0.5), color="ink", width=0.7)
    c.label((7.75, -0.5), "F^4H^3 = 0", pos="right", size="footnotesize")
