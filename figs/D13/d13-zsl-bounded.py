"""D13, Chapter 13, fig:zsl-bounded. The three cases in the proof of lem:zsl-recursion for a region C' of the old
arrangement that the new line H (accent) cuts. Bounded pieces are shaded. (a) C' is a bounded triangle: both pieces
are bounded, and so is the cut C' meet H. (b) C' is a wedge and H runs inside it to infinity: no piece is bounded.
(c) C' is a wedge and H crosses it: the cut is bounded and exactly one piece is bounded. Checked below: every corner
is computed as the meeting point of two lines, and each shaded piece lies on the right side of each of its lines."""

import numpy as np

from mhb.figlib import figure


def meet(l1, l2):
    (n1, c1), (n2, c2) = l1, l2
    return np.linalg.solve(np.array([n1, n2], dtype=float), [c1, c2])


def side(p, line):
    n, c = line
    return float(np.dot(n, p) - c)


# (a) the triangle y > 0, y < 1.6 + 1.6 x, y < 1.6 - 1.6 x, cut by H: x = 0.2
A = [(np.array([0.0, 1.0]), 0.0), (np.array([-1.6, 1.0]), 1.6), (np.array([1.6, 1.0]), 1.6)]
AH = (np.array([1.0, 0.0]), 0.2)
a_corners = [meet(A[0], A[1]), meet(A[0], A[2]), meet(A[1], A[2])]
a_cut = [meet(AH, A[0]), meet(AH, A[2])]
a_left = [a_corners[0], a_cut[0], a_cut[1], a_corners[2]]
a_right = [a_cut[0], a_corners[1], a_cut[1]]
for poly in (a_left, a_right):
    ctr = sum(poly) / len(poly)
    assert side(ctr, A[0]) > 0 and side(ctr, A[1]) < 0 and side(ctr, A[2]) < 0

# (b), (c) the wedge y > 0.9 |x| - 0.6, above both lines, drawn up to y = 1.7
W = [(np.array([-0.9, 1.0]), -0.6), (np.array([0.9, 1.0]), -0.6)]
apex = meet(W[0], W[1])
assert np.allclose(apex, [0.0, -0.6])
TOP = 1.7
BH = (np.array([1.0, 0.0]), 0.7)         # (b) H runs up inside the wedge
CH = (np.array([0.0, 1.0]), 0.6)        # (c) H crosses the wedge
b_low = meet(BH, W[0])
assert side(b_low, W[1]) > 0
c_tri = [apex, meet(CH, W[1]), meet(CH, W[0])]
ctr = sum(c_tri) / 3
assert side(ctr, W[0]) > 0 and side(ctr, W[1]) > 0 and side(ctr, CH) < 0


def wedge_end(line):
    n, c = line                      # the point of the line at height TOP
    return np.array([(c - n[1] * TOP) / n[0], TOP])


ALT = ("Three small pictures. (a) A triangle cut by a thick line into two pieces, both shaded. (b) A wedge open "
       "upward with a thick vertical line inside it that goes up to infinity; nothing is shaded. (c) The same wedge "
       "cut by a thick horizontal line; the small triangle under the line is shaded.")


@figure("d13-zsl-bounded", size=(4.6, 1.75), panels=3, aspect="equal", alt=ALT)
def bounded(a, b, c):
    a.region([tuple(p) for p in a_left])
    a.region([tuple(p) for p in a_right])
    a.segment((-1.6, 0.0), (1.6, 0.0), width=0.9)
    for ln in A[1:]:
        p = meet(ln, (np.array([0.0, 1.0]), -0.25))
        q = meet(ln, (np.array([0.0, 1.0]), 1.85))
        a.segment(tuple(p), tuple(q), width=0.9)
    a.segment((0.2, -0.3), (0.2, 1.9), color="accent", width=1.8)
    a.caption = r"$2 = 1 + 1$"
    for cv, hl in ((b, BH), (c, CH)):
        for ln in W:
            q = wedge_end(ln)
            low = apex - 0.35 * (q - apex) / np.linalg.norm(q - apex)
            cv.segment(tuple(low), tuple(q), width=0.9)
    c.region([tuple(p) for p in c_tri])
    b.segment((0.7, -0.3), (0.7, TOP + 0.1), color="accent", width=1.8)
    c.segment((-1.65, 0.6), (1.65, 0.6), color="accent", width=1.8)
    b.caption = r"$0 = 0 + 0$"
    c.caption = r"$1 = 0 + 1$"
