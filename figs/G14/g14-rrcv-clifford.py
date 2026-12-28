"""G14, Chapter 6, fig:rrcv-clifford. The pairs (deg D, h^0(D) - 1) of the effective divisors for the genus 6."""

from mhb.figlib import FULL, figure

G, TOP = 6, 12
SPECIAL = [(d, r) for d in range(1, 2 * G - 2) for r in range(TOP) if r >= d - G + 1 and 2 * r < d]
LINE = [(2 * r, r) for r in range(G)]                       # the multiples of the hyperelliptic pencil, and K
FREE = [(d, d - G) for d in range(G, TOP + 1)]
# Riemann-Roch: K - D has the pair (2g - 2 - d, r - d + g - 1), so the special pairs are symmetric
flip = {(2 * G - 2 - d, r - d + G - 1) for d, r in SPECIAL}
assert flip == set(SPECIAL) and LINE[-1] == (2 * G - 2, G - 1) and not set(SPECIAL) & set(FREE + LINE)

ALT = ("Dots in a plane with the degree to the right and h^0 - 1 upwards. One line goes from 0 with slope one half to the "
       "point K at degree 10 and height 5, and it has rings at the degrees 2, 4, 6, 8. A second line has slope 1 and starts "
       "at degree 6. Between the two lines are the dots of the special divisors.")


@figure("g14-rrcv-clifford", size=(FULL, 2.75), alt=ALT)
def clifford(c):
    c.arrow((-0.4, 0), (TOP + 0.9, 0), color="muted", width=0.8)
    c.arrow((0, -0.3), (0, 6.5), color="muted", width=0.8)
    c.label((TOP + 0.9, 0), r"\deg D", pos="right", size="small", color="muted")
    c.label((0, 6.5), "h^0(D) - 1", pos="right", size="small", color="muted")
    for d in range(0, TOP + 1, 2):
        c.tick((d, 0), color="muted")
        c.label((d, -0.2), str(d), pos="below", size="footnotesize")
    for r in range(1, 7):
        c.tick((0, r), direction=(1, 0), color="muted")
        c.label((-0.12, r), str(r), pos="left", size="footnotesize")
    c.segment((0, 0), (2 * G - 2, G - 1), color="series2", width=1.3)
    c.segment((G, 0), (TOP + 0.4, TOP + 0.4 - G), color="series1", width=1.3)
    for p in SPECIAL:
        c.point(p, color="muted", r=2.3)
    for p in FREE:
        c.point(p, color="series1", r=2.6)
    for p in LINE:
        c.point(p, color="series2", hollow=p not in (LINE[0], LINE[-1]), r=2.9)
    c.label((2 * G - 2.1, G - 0.9), "K", pos="above left", size="small", color="series2")
    c.label((-0.15, 0.1), "0", pos="above left", size="small", color="series2")
    c.label((3.8, 2.2), r"\frac{1}{2}\deg D", pos="above left", size="small", color="series2")
    c.label((9.3, 3.0), r"\deg D - g", pos="below right", size="small", color="series1")
