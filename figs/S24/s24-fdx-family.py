"""S24, Chapter 5, fig:fdx-family (03-fdx-eccentricity.md).

The conics with the focus F = (0, 0), the directrix x = -1 and the eccentricities e = 0.5, 0.8, 1 and 1.5. In polar
form a point at the angle s from the positive x-axis has the distance r = e / (1 - e cos s) from F; for e = 1.5 the
formula gives the branch near F.
"""
import math

from mhb.figlib import WIDE, figure

ES = (0.5, 0.8, 1.0, 1.5)
X0, X1, Y0, Y1 = -1.6, 5.4, -3.2, 3.2
for e in ES:
    s = 2.0
    r = e / (1 - e * math.cos(s))
    x, y = r * math.cos(s), r * math.sin(s)
    assert abs(math.hypot(x, y) - e * (x + 1)) < 1e-12

ALT = ("A vertical directrix x = -1 and the focus F at the origin. Four curves around F: a small ellipse for "
       "e = 0.5, a longer ellipse for e = 0.8 that reaches to x = 4, a parabola for e = 1 that opens to the right, "
       "and one branch of a hyperbola for e = 1.5, which opens to the right more widely. All four cross the x-axis "
       "to the left of F, between F and the directrix.")


def branch(e, n=400):
    out, cur = [], []
    for i in range(n + 1):
        s = -math.pi + 2 * math.pi * i / n
        den = 1 - e * math.cos(s)
        ok = den > 1e-9
        if ok:
            r = e / den
            x, y = r * math.cos(s), r * math.sin(s)
            ok = X0 <= x <= X1 and Y0 <= y <= Y1
        if ok:
            cur.append((x, y))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    if len(out) > 1 and out[0][0] == out[-1][-1]:
        out = [out[-1] + out[0]] + out[1:-1]
    return out


@figure("s24-fdx-family", size=(WIDE, 3.0), aspect="equal", alt=ALT)
def family(c):
    c.axes(X0, X1, Y0, Y1, xticks=[1, 2, 3, 4], xticklabels=["", "2", "3", ""], yticks=[], zero="")
    for x in (1, 4):   # an ellipse ends at each of these ticks, so the number goes to its right
        c.label((x, 0), str(x), pos="below right", size="footnotesize", gap=2.6)
    c.segment((-1, Y0), (-1, Y1), color="ink", width=1.2)
    c.label((-1, Y1), r"\ell", pos="left")
    for e, col, lab, at in ((0.5, "accent", "e = 0.5", (1.0, 0.0)), (0.8, "accent", "e = 0.8", (4.0, 0.0)),
                            (1.0, "ink", "e = 1", None), (1.5, "muted", "e = 1.5", None)):
        for seg in branch(e):
            c.curve(seg, color=col)
    c.label((0.6, -0.5), "e = 0.5", pos="below right", size="footnotesize")
    c.label((1.8, -1.36), "e = 0.8", pos="below", size="footnotesize")
    c.label((4.4, 2.6), "e = 1", pos="above left", size="footnotesize")
    c.label((2.3, 3.0), "e = 1.5", pos="left", size="footnotesize")
    c.point((0, 0), "F", pos="below right", color="accent")
