"""T5, Chapter 4, fig:lcdv-units. The three parts of the group of Q_5: an integer, a root of unity, a 5-adic exponent.

The program finds the coordinates of 7: the root [2] modulo 125 and the exponent a with 7 = [2] 6^a modulo 125.
"""

from mhb.figlib import FULL, figure, tint

ROOT = pow(7, 25, 125)
assert ROOT == pow(2, 25, 125) == 57
FOUND = [a for a in range(25) if ROOT * pow(6, a, 125) % 125 == 7]
assert FOUND == [20]
A0, A1 = FOUND[0] % 5, FOUND[0] // 5
assert (A0, A1) == (0, 4)

ALT = ("Three diagrams with a multiplication sign between them. The first is a vertical line of integers from -2 to 2 "
       "with 0 marked. The second is a circle with the four points [1], [2], [4], [3], and [2] is marked. The third is a "
       "tree with five branches and five more at each, and the marked path goes to the class 0 modulo 5 and then to "
       "the class 20 modulo 25.")


@figure("t5-lcdv-units", size=(FULL, 2.3), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.0, 14.0, -2.75, 2.75)
    c.segment((0, -2.3), (0, 2.3), color="muted", width=0.8)
    for m in range(-2, 3):
        c.point((0, 0.95 * m), color="accent" if m == 0 else "muted", r=3.0 if m == 0 else 1.8)
        c.label((0.15, 0.95 * m), str(m), pos="right", size="footnotesize")
    c.label((1.35, 0), r"\times", pos="center", size="small")
    x = 3.4
    c.circle((x, 0), 1.15, color="muted", width=0.8)
    for a, p, pos in ((1, (1.15, 0), "right"), (2, (0, 1.15), "above"), (4, (-1.15, 0), "left"), (3, (0, -1.15), "below")):
        c.point((x + p[0], p[1]), color="accent" if a == 2 else "muted", r=3.0 if a == 2 else 1.8)
        c.label((x + p[0], p[1]), f"[{a}]", pos=pos, size="footnotesize")
    c.label((5.75, 0), r"\times", pos="center", size="small")
    top, y1, y2 = (9.9, 1.75), 0.35, -1.25
    centers = [9.9 + 1.5 * (i - 2) for i in range(5)]
    for i, cx in enumerate(centers):
        c.segment(top, (cx, y1), color="accent" if i == A0 else "muted", width=1.7 if i == A0 else 0.7)
        for j in range(5):
            on = (i, j) == (A0, A1)
            q = (cx + 0.27 * (j - 2), y2)
            c.segment((cx, y1), q, color="accent" if on else "muted", width=1.7 if on else 0.6)
            c.point(q, color="accent" if on else "muted", r=2.8 if on else 1.2)
        c.point((cx, y1), color="accent" if i == A0 else "muted", r=2.6 if i == A0 else 1.8)
        c.label((cx - 0.08, y1 + 0.02), str(i), pos="left", size="scriptsize")
    c.point(top, color="accent", r=2.6)
    c.label((centers[A0] + 0.27 * (A1 - 2), y2 - 0.05), str(FOUND[0]), pos="below", size="scriptsize")
    c.label((0.1, -2.6), "m", pos="center", size="footnotesize", color="muted")
    c.label((x, -2.6), r"\zeta", pos="center", size="footnotesize", color="muted")
    c.label((9.9, -2.6), "a", pos="center", size="footnotesize", color="muted")
    for y, m in ((y1, 5), (y2, 25)):
        c.label((13.35, y), rf"\text{{mod }}{m}", pos="right", size="scriptsize", color="muted")
