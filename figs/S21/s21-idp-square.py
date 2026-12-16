"""S21, Chapter 9, fig:idp-square (02-idp-disjoint.md).

Two unit squares, where area is probability. Left: A and B are disjoint vertical strips (P(A) = 0.3, P(B) = 0.4),
so P(A and B) = 0. Right: A is a vertical strip of width 0.3 and B a horizontal strip of height 0.4; they cross in
a rectangle of area 0.12 = 0.3 * 0.4. B is drawn half transparent, and the crossing has its own outline, so the
crossing shows.
"""
from mhb.figlib import FILL, FULL, figure, tint

pa, pb = 0.3, 0.4
assert abs(pa * pb - 0.12) < 1e-12 and pa + pb <= 1
S = 3.0  # side of each square
GAP = 1.4


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


@figure("s21-idp-square", size=(FULL * 0.8, 2.2), alt="Two squares of side one. In the left square, two vertical strips A and B lie side by side and do not meet. In the right square, a vertical strip A of width P of A crosses a horizontal strip B of height P of B. The crossing is a small dark rectangle of area P of A times P of B.")
def square(c):
    # left: exclusive
    c.region(rect(0, 0, pa * S, S), color="series1", k=0.45)
    c.region(rect(0.55 * S, 0, (0.55 + pb) * S, S), color="series2", k=0.45)
    c.polygon(rect(0, 0, S, S), color="ink")
    c.label((pa * S / 2, S / 2), "A", pos="center")
    c.label(((0.55 + pb / 2) * S, S / 2), "B", pos="center")
    c.text((S / 2, -0.15), "mutually exclusive", pos="below", size="footnotesize")
    # right: independent
    x0 = S + GAP
    c.region(rect(x0, 0, x0 + pa * S, S), color="series1", k=0.45)
    c.path(rect(x0, (1 - pb) * S, x0 + S, S), color=None, closed=True, fill=tint("series2", 0.45), opacity=0.55,
           layer=FILL)
    c.polygon(rect(x0, (1 - pb) * S, x0 + pa * S, S), color="ink")
    c.polygon(rect(x0, 0, x0 + S, S), color="ink")
    c.label((x0 + pa * S / 2, 0.3 * S), "A", pos="center")
    c.label((x0 + 0.65 * S, (1 - pb / 2) * S), "B", pos="center")
    c.brace((x0, 0), (x0 + pa * S, 0), r"P(A)", size="footnotesize")
    c.brace((x0 + S, S), (x0 + S, (1 - pb) * S), r"P(B)", size="footnotesize")
    c.text((x0 + S / 2, -0.15), "independent", pos="below", size="footnotesize")
