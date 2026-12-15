"""F1, Chapter 9, fig:factor-tree-360. Two factor trees of 360 with the same leaves.

Each inner node n splits into two factors whose product is n; the leaves are primes. The left tree splits off the
least prime each time; the right tree starts with 360 = 12 * 30. Both end with three 2s, two 3s and one 5. The method:
the program checks each split and checks that the sorted leaves of the two trees agree.
"""

import math

from mhb.figlib import FULL, figure

# a tree is (n, left, right) or a prime n
LEFT = (360, 2, (180, 2, (90, 2, (45, 3, (15, 3, 5)))))
RIGHT = (360, (12, (4, 2, 2), 3), (30, 5, (6, 2, 3)))


def leaves(t):
    if isinstance(t, int):
        return [t]
    n, a, b = t
    va = a if isinstance(a, int) else a[0]
    vb = b if isinstance(b, int) else b[0]
    assert va * vb == n
    return leaves(a) + leaves(b)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


assert sorted(leaves(LEFT)) == sorted(leaves(RIGHT)) == [2, 2, 2, 3, 3, 5]
assert all(is_prime(p) for p in leaves(LEFT) + leaves(RIGHT))

ALT = ("Two trees. Left: 360 splits into 2 and 180, 180 into 2 and 90, 90 into 2 and 45, 45 into 3 and 15, 15 into "
       "3 and 5. Right: 360 splits into 12 and 30, 12 into 4 and 3, 4 into 2 and 2, 30 into 5 and 6, 6 into 2 and 3. "
       "The prime leaves are in colour; both trees have the leaves 2, 2, 2, 3, 3, 5.")


def draw(c, t, x, y, dx, dy, shrink=1.0):
    if isinstance(t, int):
        c.label((x, y), str(t), pos="center", color="accent", size="footnotesize")
        return
    n, a, b = t
    c.label((x, y), str(n), pos="center", size="footnotesize")
    for child, s in ((a, -1), (b, 1)):
        cx = x + s * dx
        c.path([(x + s * 0.12, y - 0.13), (cx - s * 0.08, y - dy + 0.15)], color="muted", width=0.5)
        draw(c, child, cx, y - dy, dx * shrink, dy, shrink)


@figure("f1-factor-tree-360", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def trees(a, b):
    draw(a, LEFT, 0, 0, 0.45, 0.48)
    a.caption = "the least prime first"
    draw(b, RIGHT, 0, 0, 0.85, 0.55, shrink=0.6)
    b.caption = r"start with $12 \cdot 30$"
