"""A4, Chapter 3, fig:idom-cancellation. Multiplication by 3 in Z/6 and in Z/7.

Each element x of the upper row is joined to 3x in the lower row. In Z/6 the map is three to one, so 1 · 3 = 3 · 3 = 5 · 3
although 1, 3 and 5 differ, and 3 cannot be cancelled. In Z/7 the map is a permutation, as in every domain. The
program computes the arrows and checks both facts.
"""

from mhb.figlib import HALF, figure, style, tint

CASES = [(6, 3), (7, 3)]
for n, c in CASES:
    img = [c * x % n for x in range(n)]
    if n == 6:
        assert img == [0, 3, 0, 3, 0, 3]   # three to one
    else:
        assert sorted(img) == list(range(n))

ALT = ("Two panels. In each, an upper row of dots holds the elements of a ring and a lower row holds them again, and "
       "an arrow joins each x above to 3x below. Left, for Z/6: the arrows from 0, 2 and 4 all end at 0, and the "
       "arrows from 1, 3 and 5 all end at 3; the dots 1, 2, 4 and 5 below get no arrow. Right, for Z/7: each dot "
       "below gets exactly one arrow.")


def draw(c, n, k):
    gap = 0.55
    for x in range(n):
        top, bot = (x * gap, 1.0), (k * x % n * gap, 0.0)
        c.arrow(top, (bot[0] + 0.0, bot[1] + 0.08), color="accent" if n == 6 and x % 2 else "ink",
                width=style.CTRL)
    for x in range(n):
        c.point((x * gap, 1.0), color="ink", r=1.8)
        c.label((x * gap, 1.0), str(x), pos="above", size="scriptsize")
        hit = any(k * y % n == x for y in range(n))
        c.point((x * gap, 0.0), color="ink", r=1.8, hollow=not hit)
        c.label((x * gap, 0.0), str(x), pos="below", size="scriptsize")
    c.text(((n - 1) * gap / 2, 1.55), rf"$x \mapsto 3x$ in $\mathbb{{Z}}/{n}$", size="footnotesize")


@figure("a4-idom-cancellation", size=(2 * HALF, 1.6), panels=2, alt=ALT)
def cancellation(a, b):
    draw(a, 6, 3)
    draw(b, 7, 3)
