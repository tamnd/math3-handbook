"""G27, Chapter 6, fig:eucd-colouring. The KKM labelling in the proof of thm:eucd-lebesgue, for the cover of
ex:eucd-four-sets.

The triangle Delta^2 is subdivided with M = 12 parts on each side. A vertex t = (a, b, c) / M is sent to the square
by phi(t) = (1 - t_1 / m(t), 1 - t_2 / m(t)), where m(t) is the largest coordinate, and it gets the least label j in
its carrier with phi(t) in K_j. Here K_0 = F_4, K_1 = F_1 u F_3 and K_2 = F_2. All arithmetic is exact. The program
checks that a label exists (the KKM condition), that the labels form a Sperner labelling, and that the number of
small triangles with all three labels is odd. It shades these triangles and draws the kite where t_0 is largest.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

M = 12
F1 = (Fr(0), Fr(2, 3), Fr(0), Fr(1, 2))
F2 = (Fr(2, 3), Fr(1), Fr(0), Fr(1, 2))
F3 = (Fr(0), Fr(1, 3), Fr(1, 2), Fr(1))
F4 = (Fr(1, 3), Fr(1), Fr(1, 2), Fr(1))
K = {0: [F4], 1: [F1, F3], 2: [F2]}


def inside(r, x, y):
    return r[0] <= x <= r[1] and r[2] <= y <= r[3]


def phi(t):
    m = max(t)
    return 1 - t[1] / m, 1 - t[2] / m


def label(b, c):
    t = (Fr(M - b - c, M), Fr(b, M), Fr(c, M))
    x, y = phi(t)
    for j in range(3):
        if t[j] > 0 and any(inside(r, x, y) for r in K[j]):
            return j
    raise AssertionError("the KKM condition fails at %s" % (t,))


LAB = {(b, c): label(b, c) for b in range(M + 1) for c in range(M + 1 - b)}
# Sperner: the label lies in the carrier
for (b, c), j in LAB.items():
    assert (j == 0 and b + c < M) or (j == 1 and b > 0) or (j == 2 and c > 0)

SMALL = [((b, c), (b + 1, c), (b, c + 1)) for b in range(M) for c in range(M - b)]
SMALL += [((b + 1, c), (b, c + 1), (b + 1, c + 1)) for b in range(M - 1) for c in range(M - 1 - b)]
assert len(SMALL) == M * M
FULLY = [s for s in SMALL if {LAB[v] for v in s} == {0, 1, 2}]
assert len(FULLY) % 2 == 1

E0, E1, E2 = (1.5, 2.6), (0.0, 0.0), (3.0, 0.0)


def pos(b, c):
    a = M - b - c
    return ((a * E0[0] + b * E1[0] + c * E2[0]) / M, (a * E0[1] + b * E1[1] + c * E2[1]) / M)


CENTRE = ((E0[0] + E1[0] + E2[0]) / 3, (E0[1] + E1[1] + E2[1]) / 3)
MID1 = ((E0[0] + E1[0]) / 2, (E0[1] + E1[1]) / 2)
MID2 = ((E0[0] + E2[0]) / 2, (E0[1] + E2[1]) / 2)

ALT = ("A triangle with corners e_0 at the top, e_1 at the lower left and e_2 at the lower right, cut into 144 small "
       "triangles. Each vertex carries a dot: a black dot for label 0, a coloured dot for label 1 and a hollow dot "
       "for label 2. The small triangles with all three labels are shaded. Dashed lines from the centre to the "
       "midpoints of the two upper sides mark the kite where the coordinate t_0 is the largest.")


@figure("g27-eucd-colouring", size=(FULL * 0.6, 2.5), panels=1, alt=ALT)
def plot(c):
    for s in FULLY:
        c.region([pos(*v) for v in s], color="accent", k=0.7)
    for k in range(1, M):
        # the three families of lines of the subdivision
        c.construction(pos(k, 0), pos(k, M - k))
        c.construction(pos(0, k), pos(M - k, k))
        c.construction(pos(0, M - k), pos(M - k, 0))
    c.polygon([E0, E1, E2], color="ink", width=0.8)
    c.helper(CENTRE, MID1)
    c.helper(CENTRE, MID2)
    for (b, cc), j in LAB.items():
        p = pos(b, cc)
        if j == 0:
            c.point(p, color="ink", r=1.5)
        elif j == 1:
            c.point(p, color="accent", r=1.5)
        else:
            c.point(p, color="ink", hollow=True, r=1.5)
    c.label(E0, "e_0", pos="above")
    c.label(E1, "e_1", pos="below left")
    c.label(E2, "e_2", pos="below right")
    c.view(-0.35, 3.35, -0.3, 2.9)
