"""F2, Chapter 9, fig:dfn-automorphism. The automorphism x -> -x of (Z, +) on the points -5 to 5, with the points of
N filled and the negative numbers hollow; arcs join n and -n.

The program checks that the map keeps addition on the drawn range, moves 1 out of N, and maps the even numbers onto
the even numbers.
"""

from mhb.figlib import FULL, figure

R = range(-5, 6)
assert all(-(a + b) == (-a) + (-b) for a in R for b in R)
assert 1 >= 0 and -1 < 0
assert {-n for n in R if n % 2 == 0} == {n for n in R if n % 2 == 0}

ALT = ("A number line with the integers from minus 5 to 5. The points 0 to 5 are filled, the points minus 5 to minus "
       "1 are hollow. Three arcs with arrows at both ends join 1 with minus 1, 2 with minus 2 and 3 with minus 3, "
       "and are labelled x maps to minus x. No arc ends at the point 0, which is fixed.")

H_IN = 1.25


@figure("f2-dfn-automorphism", size=(FULL, H_IN), alt=ALT)
def automorphism(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx, y = W / 2, 1.1, 0.75
    c.segment((x0 - 5.6 * dx, y), (x0 + 5.6 * dx, y), color="light", width=0.4)
    for n in R:
        c.point((x0 + n * dx, y), label=rf"{n}", pos="below", hollow=n < 0, color="ink")
    for n in (1, 2, 3):
        h = 0.45 * n
        pts = [(x0 + t * dx, y + 0.15 + h * (1 - (t / n) ** 2)) for t in [n - 2 * n * k / 40 for k in range(41)]]
        c.path(pts, color="accent", width=0.6, arrow="<->", smooth=True)
    c.label((x0 + 3.3 * dx, y + 0.15 + 0.45 * 2.2), r"x \mapsto -x", pos="right", size="footnotesize",
            color="accent")
    c.label((x0 + 4.4 * dx, y + 0.5), r"\mathbb{N} \text{ filled}", pos="center", size="footnotesize", color="muted")
