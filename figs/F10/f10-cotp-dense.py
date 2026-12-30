"""F10, Chapter 9, fig:cotp-dense. A condition p and a set D that is dense below p.

The conditions live on one row of places 0, ..., 7. D is the set of the conditions that are defined at place 5. The
left column shows p = {0: 1, 2: 0}; the middle column shows three conditions q below p; the right column shows, for
each q, a condition r below q that lies in D. The program checks the order relations of the picture, and it checks by
a full search over the conditions on the places 0, ..., 5 that D is dense below p on this finite part. It also checks
that the set of the conditions with value 1 at place 5 is not dense below p, as the second q shows.
"""

from mhb.figlib import FULL, figure

from _cotp import dense_below, extends, strip

PLACES = list(range(8))
P = {0: 1, 2: 0}
QS = [{0: 1, 2: 0, 3: 1}, {0: 1, 2: 0, 5: 0}, {0: 1, 1: 1, 2: 0, 6: 1, 7: 0}]
RS = [{0: 1, 2: 0, 3: 1, 5: 1}, {0: 1, 2: 0, 5: 0}, {0: 1, 1: 1, 2: 0, 5: 0, 6: 1, 7: 0}]


def in_D(r):
    return 5 in r


for q, r in zip(QS, RS):
    assert extends(q, P) and extends(r, q) and in_D(r)
assert not in_D(P) and not in_D(QS[0]) and in_D(QS[1])
assert dense_below(P, range(6), in_D)
assert not dense_below(P, range(6), lambda r: r.get(5) == 1)
assert not any(extends(r, QS[1]) and r.get(5) == 1 for r in RS)

W = 0.3
ALT = ("Three columns of strips of eight cells, for the places 0 to 7. Left: the condition p with value 1 at place 0 "
       "and value 0 at place 2. Middle: three conditions below p, each a longer strip. Right: for each middle strip, "
       "a strip below it that is defined at place 5, framed in colour. Arrows go from p to each middle strip and from "
       "each middle strip to its right strip. The second middle strip already has place 5 and is its own witness.")


@figure("f10-cotp-dense", size=(FULL * 0.9, 1.7), aspect="auto", alt=ALT)
def dense(c):
    c.view(-0.4, 9.6, -0.35, 3.05)
    ys = [2.3, 1.2, 0.1]
    strip(c, 0.0, 1.2, P, PLACES, w=W, h=W)
    c.label((0.0 + 4 * W, 1.2 + W), "p", pos="above", size="scriptsize")
    for k in range(8):
        c.label((0.0 + (k + 0.5) * W, 1.2), str(k), pos="below", size="tiny", color="muted")
    for y, q, r in zip(ys, QS, RS):
        strip(c, 3.4, y, q, PLACES, w=W, h=W)
        strip(c, 6.8, y, r, PLACES, w=W, h=W, mark={5})
        c.arrow((8 * W + 0.15, 1.2 + W / 2), (3.3, y + W / 2), color="muted")
        c.arrow((3.4 + 8 * W + 0.1, y + W / 2), (6.7, y + W / 2), color="muted")
    c.text((3.4 + 4 * W, 2.3 + W + 0.12), "q below p", pos="above", size="scriptsize")
    c.text((6.8 + 4 * W, 2.3 + W + 0.12), "r below q, in D", pos="above", size="scriptsize", color="accent")
