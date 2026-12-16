"""A4, Chapter 6, fig:irrt-eisenstein-newton. Eisenstein's criterion as a picture of exponents of p.

For f = sum a_i x^i and a prime p, the point (i, v_i) records the exponent v_i of p in a_i. The criterion says that the
point over n is at height 0, the point over 0 at height 1, and all points lie on or above the segment between them.
Left: f = x^5 + 9x^4 + 3x^3 + 18x^2 + 27x + 6 at p = 3. Right: x^4 - 9 = (x^2 - 3)(x^2 + 3) at p = 3, whose lower
boundary runs from (0, 2) to (4, 0) through the lattice point (2, 1). The program computes the exponents, checks the
criterion for the left polynomial and its failure for the right one, and checks the factorization.
"""

from mhb.figlib import FULL, figure, tint


def val(a, p):
    if a == 0:
        return None
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


P = 3
LEFT = [6, 27, 18, 3, 9, 1]           # x^5 + 9x^4 + 3x^3 + 18x^2 + 27x + 6, from the constant term up
RIGHT = [-9, 0, 0, 0, 1]              # x^4 - 9
VL = [val(a, P) for a in LEFT]
VR = [val(a, P) for a in RIGHT]
assert VL == [1, 3, 2, 1, 2, 0] and VR == [2, None, None, None, 0]
n = len(LEFT) - 1
assert VL[0] == 1 and VL[n] == 0 and all(VL[i] >= 1 - i / n for i in range(n + 1))
assert VR[0] == 2                     # p^2 divides the constant term: the criterion fails
prod = [0] * 5
for i, a in enumerate([-3, 0, 1]):
    for j, b in enumerate([3, 0, 1]):
        prod[i + j] += a * b
assert prod == RIGHT

ALT = ("Two panels with the exponent i on the horizontal axis and the exponent of 3 on the vertical axis. Left: the "
       "points (0, 1), (1, 3), (2, 2), (3, 1), (4, 2) and (5, 0) for x^5 + 9x^4 + 3x^3 + 18x^2 + 27x + 6, all on or "
       "above the segment from (0, 1) to (5, 0), which is drawn and shaded below. Right: the points (0, 2) and (4, 0) "
       "for x^4 - 9, with the segment between them passing through the lattice point (2, 1), marked by a ring.")


def frame(c, n, top):
    c.axes(0, n + 0.3, 0, top + 0.3, xlabel="i", ylabel="v_i", xticks=range(n + 1), yticks=range(top + 1),
           grid=True, over=0.3)


@figure("a4-irrt-eisenstein-newton", size=(FULL, 2.0), panels=2, alt=ALT)
def newton(a, b):
    frame(a, 5, 3)
    a.region([(0, 0), (0, 1), (5, 0)], color="accent")
    a.segment((0, 1), (5, 0), color="accent", width=1.2)
    for i, v in enumerate(VL):
        a.point((i, v), color="ink", r=2.0)
    frame(b, 4, 3)
    b.segment((0, 2), (4, 0), color="accent", width=1.2)
    b.point((2, 1), color="accent", hollow=True, r=3.0)
    for i, v in enumerate(VR):
        if v is not None:
            b.point((i, v), color="ink", r=2.0)
