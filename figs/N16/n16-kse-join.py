"""N16, Chapter 8, fig:kse-join. Two partitions of the unit square and their join, with the measures of the cells.

The partition xi has the upper half and two quarters. The partition eta has the two sides of the line from (1/4, 0) to
(3/4, 1). The program cuts with fractions and asserts all measures in units of 1/16.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

h, q, t = Fr(1, 2), Fr(1, 4), Fr(3, 4)
XI = [[(0, h), (1, h), (1, 1), (0, 1)], [(0, 0), (h, 0), (h, h), (0, h)], [(h, 0), (1, 0), (1, h), (h, h)]]
XI = [[(Fr(x), Fr(y)) for x, y in p] for p in XI]


def side(p):
    """Positive on the right of the line from (1/4, 0) to (3/4, 1)."""
    return p[0] - q - p[1] / 2


def clip(poly, sign):
    out = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        da, db = sign * side(a), sign * side(b)
        if da >= 0:
            out.append(a)
        if da * db < 0:
            s = da / (da - db)
            out.append((a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1])))
    return out


def area(poly):
    return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(poly, poly[1:] + poly[:1]))) / 2


def middle(poly):
    """The center of mass."""
    s = [(a[0] * b[1] - a[1] * b[0], a[0] + b[0], a[1] + b[1]) for a, b in zip(poly, poly[1:] + poly[:1])]
    w = sum(u for u, _, _ in s)
    return float(sum(u * x for u, x, _ in s) / (3 * w)), float(sum(u * y for u, _, y in s) / (3 * w))


SQUARE = [(Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(1), Fr(1)), (Fr(0), Fr(1))]
ETA = [clip(SQUARE, -1), clip(SQUARE, 1)]
JOIN = [(i, k, clip(p, s)) for i, p in enumerate(XI) for k, s in enumerate((-1, 1))]
JOIN = [(i, k, p) for i, k, p in JOIN if len(p) > 2 and area(p) > 0]
assert [16 * area(p) for p in XI] == [8, 4, 4] and [16 * area(p) for p in ETA] == [8, 8]
assert [16 * area(p) for _, _, p in JOIN] == [5, 3, 3, 1, 4]

LOOK = {0: ("accent", 0.3), 1: ("light", 0.25), 2: ("muted", 0.4)}
ALT = ("Three unit squares. The first is cut into its upper half and two lower quarters with the numbers 8, 4 and 4. "
       "The second is cut by a steep line through the center into two parts with the number 8. The third shows both "
       "cuts and five cells with the numbers 5, 3, 3, 1 and 4.")


@figure("n16-kse-join", size=(FULL * 0.9, 1.75), panels=3, share=True, alt=ALT)
def join(left, mid, right):
    def cell(c, poly, look):
        c.region([(float(x), float(y)) for x, y in poly], color=look[0], k=look[1], edge="ink", width=0.8)
        x, y = middle(poly)
        c.label((x, y), str(16 * area(poly)), pos="center", size="footnotesize")

    for i, p in enumerate(XI):
        cell(left, p, LOOK[i])
    for k, p in enumerate(ETA):
        cell(mid, p, (("light", 0.1), ("muted", 0.25))[k])
    for i, _, p in JOIN:
        cell(right, p, LOOK[i])
    for c, name in ((left, r"\xi"), (mid, r"\eta"), (right, r"\xi \vee \eta")):
        c.label((0.5, 1), name, pos="above", size="small", gap=4)
