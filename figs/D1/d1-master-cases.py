"""D1, Chapter 16, fig:master-cases. The three cases of the master theorem as trees of calls.

Each panel shows the first three levels of the tree of calls of T(n) = a T(n/2) + n^d: the root, its a children and
its a^2 grandchildren, as dots joined by thin lines. To the right of each level is a bar whose length is the work of
the level, a^k (n/2^k)^d, as a fraction of the largest of the three, and the work itself. The panels are
2T(n/2) + n^2 (the levels shrink by 1/2), 2T(n/2) + n (all levels equal) and 4T(n/2) + n (the levels grow by 2).
The method: the program computes the work of each level as a multiple of n^d with exact fractions, and checks the
ratios 1/2, 1 and 2 and the labels.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style, tint

CASES = [(2, 2, ["n^2", "n^2/2", "n^2/4"], "$T(n) = 2T(n/2) + n^2$"),
         (2, 1, ["n", "n", "n"], "$T(n) = 2T(n/2) + n$"),
         (4, 1, ["n", "2n", "4n"], "$T(n) = 4T(n/2) + n$")]
LEVELS = 3


def work(a, d, k):
    """The work of level k of the tree of a T(n/2) + n^d, as a multiple of n^d."""
    return Fraction(a) ** k / Fraction(2) ** (d * k)


for (a, d, labels, _), ratio in zip(CASES, (Fraction(1, 2), 1, 2)):
    assert all(work(a, d, k + 1) / work(a, d, k) == ratio for k in range(LEVELS - 1))
    shown = [str(work(a, d, k)) for k in range(LEVELS)]
    want = {2: ["1", "1/2", "1/4"], 1: ["1", "1", "1"]}[d] if a == 2 else ["1", "2", "4"]
    assert shown == want

ALT = ("Three trees of dots, each with three levels, and bars to their right. Left: a binary tree, with the work "
       "n^2, n^2/2, n^2/4 on its levels; the bars get shorter downward. Middle: a binary tree with work n on each "
       "level; the bars are equal. Right: a tree with four children per vertex, 1, 4 and 16 dots, with work n, 2n, "
       "4n; the bars get longer downward.")

DY = 0.62
TW = 1.9        # the width of the tree
BX = 2.15       # the left end of the bars
BL = 0.75       # the longest bar
BH = 0.16


@figure("d1-master-cases", size=(FULL, 1.75), panels=3, alt=ALT)
def master_cases(*cvs):
    for cv, (a, d, labels, cap) in zip(cvs, CASES):
        prev = None
        top = max(work(a, d, k) for k in range(LEVELS))
        for k in range(LEVELS):
            y = -k * DY
            m = a ** k
            xs = [(j + 0.5) * TW / m for j in range(m)]
            if prev is not None:
                for j, x in enumerate(xs):
                    cv.segment((prev[j // a], y + DY), (x, y), color="muted", width=style.CONSTR)
            for x in xs:
                cv.point((x, y), r=1.3 if k < 2 else 1.0)
            frac = float(work(a, d, k) / top)
            cv.polygon([(BX, y - BH / 2), (BX + BL * frac, y - BH / 2), (BX + BL * frac, y + BH / 2),
                        (BX, y + BH / 2)], color="accent", width=style.CTRL, fill=tint("accent", 0.5))
            cv.label((BX + BL + 0.08, y), labels[k], pos="right", size="footnotesize")
            prev = xs
        cv.label((TW / 2, -(LEVELS - 1) * DY - 0.2), r"\vdots", pos="below", size="footnotesize", color="muted")
        cv.caption = cap
