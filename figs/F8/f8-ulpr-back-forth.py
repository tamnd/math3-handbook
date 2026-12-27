"""F8, Chapter 3, fig:ulpr-back-forth. One step of the back-and-forth construction.

The program runs the step on finite pieces of the rational order, where a map is partial elementary exactly when it
keeps the order: four pairs, then a partner for m on the right, then a partner for n on the left.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure, tint

PAIRS = [(Q(0), Q(5)), (Q(2), Q(7)), (Q(3), Q(8)), (Q(6), Q(9))]
M_NEW, N_NEW = Q(4), Q(6)


def keeps_order(pairs):
    return all((a < b) == (x < y) and (a == b) == (x == y) for a, x in pairs for b, y in pairs)


def partner(pairs, m):
    """A solution of the finitely many conditions x > f(a) for a < m and x < f(a) for a > m."""
    low = max([x for a, x in pairs if a < m], default=None)
    high = min([x for a, x in pairs if a > m], default=None)
    if low is None:
        return high - 1
    return low + 1 if high is None else (low + high) / 2


assert keeps_order(PAIRS) and M_NEW not in [a for a, _ in PAIRS] and N_NEW not in [x for _, x in PAIRS]
FORTH = PAIRS + [(M_NEW, partner(PAIRS, M_NEW))]
BACK = FORTH + [(partner([(x, a) for a, x in FORTH], N_NEW), N_NEW)]
assert keeps_order(FORTH) and keeps_order(BACK) and len(BACK) == 6

ALT = ("Two tall boxes, the ultrapowers M* on the left and N* on the right. Each contains a shaded region with four "
       "points, and four parallel lines with the name f_alpha join them. Below the regions, an accent arrow with the "
       "word first leads from the point m_alpha on the left to a hollow point on the right. Below it, an accent arrow "
       "with the word then leads from the point n_alpha on the right to a hollow point on the left.")


@figure("f8-ulpr-back-forth", size=(FULL * 0.9, 2.5), alt=ALT)
def step(c):
    a, b, w = 1.5, 8.0, 1.5
    for x, name in ((a, r"\mathfrak{M}^*"), (b, r"\mathfrak{N}^*")):
        c.rounded_rect(x - w, -2.05, x + w, 2.65, 0.3, color="ink", width=0.7)
        c.rounded_rect(x - w + 0.25, 0.1, x + w - 0.25, 2.4, 0.3, color="muted", width=0.6, fill=tint("accent", 0.85))
        c.label((x, 2.65), name, pos="above", size="small", gap=3)
    for k in range(len(PAIRS)):
        y = 2.0 - 0.5 * k
        c.segment((a, y), (b, y), color="ink", width=0.6)
        c.point((a, y), r=2.0)
        c.point((b, y), r=2.0)
    c.label(((a + b) / 2, 2.0), r"f_\alpha", pos="above", size="small", gap=3)
    y1, y2 = -0.55, -1.45
    for y, p, q, name, side, word in ((y1, a, b, r"m_\alpha", "left", "first"),
                                      (y2, b, a, r"n_\alpha", "right", "then")):
        d = 0.16 if q > p else -0.16
        c.arrow((p + d, y), (q - d, y), color="accent", width=0.9)
        c.point((p, y), r=2.4, color="accent")
        c.point((q, y), r=2.4, color="accent", hollow=True)
        c.label((p, y), name, pos=side, size="footnotesize", color="accent", gap=5)
        c.text(((a + b) / 2, y), word, pos="above", size="footnotesize", color="accent", gap=3)
