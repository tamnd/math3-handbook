"""F8 Chapter 7, fig:mtyp-opening. Six conditions q < x < r with rational ends that close in on the gap at sqrt(2).

The program works with exact fractions. It checks that each bracket (q, r) has q^2 < 2 < r^2 with q, r > 0, so that
sqrt(2) lies inside it, that each bracket lies inside the one above it, that the lengths go down, and that each finite
set of the brackets has a rational solution, namely a rational point of the last bracket of the set.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure, tint

BRACKETS = [(Q(1), Q(2)), (Q(6, 5), Q(7, 4)), (Q(13, 10), Q(8, 5)), (Q(4, 3), Q(3, 2)), (Q(7, 5), Q(10, 7)),
            (Q(7, 5), Q(17, 12))]
NAMES = [r"1 < x < 2", r"\tfrac{6}{5} < x < \tfrac{7}{4}", r"\tfrac{13}{10} < x < \tfrac{8}{5}",
         r"\tfrac{4}{3} < x < \tfrac{3}{2}", r"\tfrac{7}{5} < x < \tfrac{10}{7}", r"\tfrac{7}{5} < x < \tfrac{17}{12}"]
ROOT = 1.4142135623730951

for k, (q, r) in enumerate(BRACKETS):
    assert 0 < q < r and q * q < 2 < r * r and float(q) < ROOT < float(r)
    if k:
        p, s = BRACKETS[k - 1]
        assert p <= q and r <= s and r - q < s - p
    mid = (q + r) / 2
    assert all(a < mid < b for a, b in BRACKETS[:k + 1])
assert abs(ROOT * ROOT - 2) < 1e-15

ALT = ("A number line from 1 to 2 with a hollow dot at the square root of 2, near 1.414. Under it six horizontal "
       "brackets, one below the other, each shorter than the one above and each around the hollow dot. On the right "
       "of each bracket stands its condition, from 1 < x < 2 down to 7/5 < x < 17/12.")

S = 7.0


def X(t):
    return (float(t) - 1) * S


@figure("f8-mtyp-opening", size=(FULL * 0.82, 2.5), alt=ALT)
def opening(c):
    dy = 0.42
    c.segment((X(0.92), 0), (X(2.08), 0), color="ink", width=0.6)
    for t, name in ((1, "1"), (1.5, r"\tfrac{3}{2}"), (2, "2")):
        c.tick((X(t), 0), (0, 1), length=4.0)
        c.label((X(t), 0), name, pos="above", size="footnotesize", gap=3)
    c.segment((X(ROOT), 0), (X(ROOT), -dy * len(BRACKETS) - 0.15), color=tint("accent", 0.5), width=0.5,
              dash="dashed")
    c.point((X(ROOT), 0), label=r"\sqrt{2}", pos="above", hollow=True, color="accent", gap=3)
    for k, ((q, r), name) in enumerate(zip(BRACKETS, NAMES)):
        y = -dy * (k + 1)
        c.segment((X(q), y), (X(r), y), color="ink", width=1.0)
        for t in (q, r):
            c.segment((X(t), y - 0.09), (X(t), y + 0.09), color="ink", width=1.0)
        c.label((X(2.12), y), name, pos="right", size="footnotesize", gap=2)
