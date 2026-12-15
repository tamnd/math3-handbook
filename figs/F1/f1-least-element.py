"""F1, Chapter 7, fig:least-element. A nonempty set of natural numbers has a least element; a set of positive
rational numbers need not have one.

(a) The set S = {3, 5, 6, 9, 10, 14} on the line of the natural numbers, with its least element 3 marked. Below 3
there are only the finitely many numbers 0, 1, 2 to test. (b) The set {1, 1/2, 1/3, ...} of positive rationals: its
elements crowd toward 0, which is not in the set, and no element is the least. The method: the program computes
min S and checks that no element of S is smaller; for (b) it checks that each 1/n has 1/(n + 1) below it.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

S = [3, 5, 6, 9, 10, 14]
LEAST = min(S)
assert LEAST == 3 and all(s >= LEAST for s in S)
R = [Fraction(1, n) for n in range(1, 41)]
assert all(R[k + 1] < R[k] for k in range(len(R) - 1))

ALT = ("Two number lines. In the first the dots 3, 5, 6, 9, 10 and 14 are marked, and 3 is drawn larger as the least "
       "element. In the second the points 1, 1/2, 1/3, 1/4 and so on crowd toward 0, which is drawn as a hollow dot.")


@figure("f1-least-element", size=(FULL, 1.15), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def least(a, b):
    a.number_line(0, 15, 1, every=1, size="scriptsize")
    for s in S:
        a.point((s, 0), color="accent" if s == LEAST else "ink", r=3.0 if s == LEAST else 2.0)
    a.label((LEAST, 0), r"\min S", pos="above", color="accent", gap=5)
    a.caption = r"$S \subseteq \mathbb{N}$ has a least element"
    b.number_line(0, 1, 0.25, labels=False)
    for x in R:
        b.point((float(x), 0), r=1.4)
    b.point((0, 0), hollow=True, r=2.0)
    b.label((0, 0), "0", pos="below", size="footnotesize", gap=4)
    for n in (1, 2, 3, 4):
        b.label((1 / n, 0), r"\tfrac{1}{%d}" % n if n > 1 else "1", pos="below", size="footnotesize", gap=4)
    b.caption = r"$\{1/n\}$ has no least element"
