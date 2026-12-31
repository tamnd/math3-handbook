"""C23, Chapter 2, fig:lvco-resources. The plane of the two resource levels in ex:lvco-three-on-two, with
B = ((1, 0), (0, 1), (1, 1)) and m = (1, 1, 1.5). Species i breaks even on the line (B R)_i = m_i, which is normal
to the row b_i of B.

The program checks that each pair of lines meets at the points (1, 1), (0.5, 1) and (1, 0.5) of the text, that no
point lies on all three lines, and that each arrow is normal to its line.
"""

from mhb.figlib import figure

B = ((1, 0), (0, 1), (1, 1))
M = (1, 1, 1.5)


def meet(i, j):
    (a, b), (c, d) = B[i], B[j]
    det = a * d - b * c
    return ((M[i] * d - b * M[j]) / det, (a * M[j] - M[i] * c) / det)


MEET = {(0, 1): meet(0, 1), (0, 2): meet(0, 2), (1, 2): meet(1, 2)}
assert MEET == {(0, 1): (1.0, 1.0), (0, 2): (1.0, 0.5), (1, 2): (0.5, 1.0)}, MEET
for (i, j), p in MEET.items():
    k = 3 - i - j
    assert abs(B[k][0] * p[0] + B[k][1] * p[1] - M[k]) > 0.4
# the lines, as two end points each, and the foot and the tip of the arrow of each row
LINES = (((1, 0), (1, 1.8)), ((0, 1), (1.8, 1)), ((0, 1.5), (1.5, 0)))
ARROWS = (((1, 1.55), (1.3, 1.55)), ((1.55, 1), (1.55, 1.3)), ((0.3, 1.2), (0.5, 1.4)))
for (p, q), (f, t), b, m in zip(LINES, ARROWS, B, M):
    assert abs(b[0] * f[0] + b[1] * f[1] - m) < 1e-12
    d = (t[0] - f[0], t[1] - f[1])
    assert abs(d[0] * b[1] - d[1] * b[0]) < 1e-12 and d[0] * b[0] + d[1] * b[1] > 0

ALT = ("Axes R1 across and R2 up, both from 0 to 1.8. Three lines: the vertical line R1 = 1, the horizontal line "
       "R2 = 1, and the line R1 + R2 = 1.5 from (0, 1.5) to (1.5, 0). Each line has a short arrow at right angles to "
       "it, labelled b1, b2 and b3. Dots mark the three points where two lines meet, (1, 1), (0.5, 1) and (1, 0.5); "
       "the three lines have no common point.")


@figure("c23-lvco-resources", size=(3.2, 3.0), aspect="equal", alt=ALT)
def resources(c):
    c.axes(0, 1.8, 0, 1.8, xlabel="R_1", ylabel="R_2", xticks=[0.5, 1, 1.5], yticks=[0.5, 1, 1.5], over=0.2)
    for (p, q), (f, t), col, k in zip(LINES, ARROWS, ("series1", "series2", "series3"), (1, 2, 3)):
        c.segment(p, q, color=col)
        c.arrow(f, t, color=col)
        c.label(t, "\\mathbf{b}_%d" % k, pos="above right" if k != 3 else "above", size="footnotesize", color=col)
    for p in MEET.values():
        c.point(p)
