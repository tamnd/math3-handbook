"""N16, Chapter 10, fig:edc-relative. The relatively independent joining over a factor with three points.

The space X has six points with the weights 4, 4, 2, 3, 2, 5 in units of 1/20. The factor map sends the first three
to a, the next two to b and the last one to c. The program asserts, in fractions, that the joining has the sum 1 and
both projections mu, and that the integral formula holds for indicators of points.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

W = [F(k, 20) for k in (4, 4, 2, 3, 2, 5)]
TO = [0, 0, 0, 1, 1, 2]
NU = [sum(w for w, t in zip(W, TO) if t == y) for y in range(3)]
LAM = [[NU[TO[i]] * (W[i] / NU[TO[i]]) * (W[j] / NU[TO[j]]) if TO[i] == TO[j] else F(0) for j in range(6)]
       for i in range(6)]
assert sum(W) == 1 and sum(map(sum, LAM)) == 1
assert [sum(r) for r in LAM] == W and [sum(LAM[i][j] for i in range(6)) for j in range(6)] == W
for i in range(6):
    for j in range(6):       # the integral of E(1_i | Y) E(1_j | Y)
        assert LAM[i][j] == sum(W[k] * (W[i] / NU[TO[i]] if TO[i] == TO[k] else 0)
                                * (W[j] / NU[TO[j]] if TO[j] == TO[k] else 0) for k in range(6))
TOP = max(map(max, LAM))
XPOS = [0.0, 0.8, 1.6, 2.8, 3.6, 4.8]
YPOS = [0.8, 3.2, 4.8]

ALT = ("Left, six points of X in groups of three, two and one, with a bar on each point, and arrows from the groups "
       "down to the three points a, b, c of Y. Right, a grid of six by six cells. Only the cells of three square "
       "blocks on the diagonal are shaded, darker for a larger weight.")


@figure("n16-edc-relative", size=(FULL * 0.95, 2.5), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def relative(left, right):
    for x, w, t in zip(XPOS, W, TO):
        h = 6 * float(w)
        left.polygon([(x - 0.2, 0.15), (x + 0.2, 0.15), (x + 0.2, 0.15 + h), (x - 0.2, 0.15 + h)],
                     fill=tint("accent", 0.6), color="accent", width=0.6)
        left.point((x, 0), color="ink")
        left.arrow((x + 0.12 * (YPOS[t] - x), -0.2), (x + 0.88 * (YPOS[t] - x), -1.4), color="muted", width=0.6)
    for y, name in zip(YPOS, "abc"):
        left.point((y, -1.6), color="ink", r=2.2)
        left.label((y, -1.6), name, pos="below", size="footnotesize", gap=4)
    left.label((-0.3, 0), "X", pos="left", size="footnotesize", gap=5)
    left.label((-0.3, -1.6), "Y", pos="left", size="footnotesize", gap=5)
    for i in range(6):
        for j in range(6):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if LAM[i][j]:
                right.polygon(q, fill=tint("accent", 1 - 0.9 * float(LAM[i][j] / TOP)), color="muted", width=0.3)
            else:
                right.polygon(q, color="muted", width=0.3)
    lo = 0
    for y, name in enumerate("abc"):
        n = TO.count(y)
        right.polygon([(lo, lo), (lo + n, lo), (lo + n, lo + n), (lo, lo + n)], color="ink", width=1.1)
        right.label((lo + n / 2, 0), name, pos="below", size="footnotesize", gap=4)
        right.label((0, lo + n / 2), name, pos="left", size="footnotesize", gap=4)
        lo += n
