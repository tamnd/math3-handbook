"""N3, Chapter 4, fig:cpt-bisection.

The halving in the second proof of the Heine-Borel theorem. Suppose an open cover of the square Q_0 = [0, 1]^2 has
no finite subcover. Cut Q_0 into four closed squares of half the side; one of them, Q_1, has no finite subcover
either. Cut Q_1 in the same way, and so on. The squares Q_k are nested with sides 2^(-k), so they close in on one
point x, which lies in a member U of the cover. A ball about x inside U contains Q_k for large k, and then U alone
covers Q_k, a contradiction.

The method: the program fixes the point x = (0.62, 0.29) and lets Q_(k+1) be the quarter of Q_k that contains x, and
checks that each Q_(k+1) lies in Q_k and contains x.
"""

from mhb.figlib import FULL, figure

X = (0.62, 0.29)
SQ = [(0.0, 0.0, 1.0)]
for k in range(4):
    x0, y0, s = SQ[-1]
    h = s / 2
    nx = x0 + (h if X[0] >= x0 + h else 0)
    ny = y0 + (h if X[1] >= y0 + h else 0)
    SQ.append((nx, ny, h))
for (x0, y0, s), (a, b, t) in zip(SQ, SQ[1:]):
    assert x0 <= a and a + t <= x0 + s and y0 <= b and b + t <= y0 + s and t == s / 2
    assert a <= X[0] <= a + t and b <= X[1] <= b + t
ALT = ("A large square Q0 cut into four smaller squares by a cross. The lower right quarter Q1 is shaded and cut "
       "into four again; its upper left quarter Q2 is shaded darker and cut again, and so on. The shaded squares "
       "shrink towards a point x.")


@figure("n3-cpt-bisection", size=(FULL, 2.1), alt=ALT)
def bis(c):
    c.view(-0.9, 1.9, -0.1, 1.08)
    for k, (x0, y0, s) in enumerate(SQ):
        box = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]
        if k:
            c.region(box, k=0.85 - 0.12 * k)
        c.polygon(box, color="ink", width=0.8 if k == 0 else 0.5)
        if k < 4:
            c.segment((x0 + s / 2, y0), (x0 + s / 2, y0 + s), color="muted", width=0.4)
            c.segment((x0, y0 + s / 2), (x0 + s, y0 + s / 2), color="muted", width=0.4)
    c.label((0.08, 0.92), "Q_0", pos="center", size="footnotesize")
    c.label((0.92, 0.42), "Q_1", pos="center", size="footnotesize")
    c.label((1.08, 0.34), "Q_2", pos="right", size="footnotesize")
    c.segment((0.59, 0.34), (1.08, 0.34), color="muted", width=0.4)
    c.point(X, r=1.2)
    c.segment(X, (0.7, 0.1), color="muted", width=0.4)
    c.label((0.7, 0.1), "x", pos="below right", size="footnotesize")
