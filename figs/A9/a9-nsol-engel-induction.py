"""A9, Chapter 3, fig:nsol-engel-induction. The three steps of the proof of thm:nsol-engel-common.

Left panel: inside L, a maximal subalgebra K, an element a of K and an element y outside K, with an arrow from y to
the bracket [a, y] in K. Right panel: inside V, the space W killed by K, an arrow of y from W back into W, and the
vector v of W killed by y. The program checks the steps on ex:nsol-engel-n3: L = n_3 on k^3, K the span of E_23 and
E_13, and y = E_12. Then [K, y] lies in K, W is the span of e_1 and e_2, y maps W into W, and y kills e_1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

N = 3


def unit(i, j):
    return [[Fraction(int((r, c) == (i - 1, j - 1))) for c in range(N)] for r in range(N)]


def mul(a, b):
    return [[sum(a[r][k] * b[k][c] for k in range(N)) for c in range(N)] for r in range(N)]


def bracket(a, b):
    ab, ba = mul(a, b), mul(b, a)
    return [[ab[r][c] - ba[r][c] for c in range(N)] for r in range(N)]


def apply(m, v):
    return [sum(m[r][k] * v[k] for k in range(N)) for r in range(N)]


K = [unit(2, 3), unit(1, 3)]
Y = unit(1, 2)
for a in K:   # [a, y] is a combination of E_23 and E_13: only the entries (2, 3) and (1, 3) may be nonzero
    br = bracket(a, Y)
    assert all(br[r][c] == 0 for r in range(N) for c in range(N) if (r, c) not in ((1, 2), (0, 2)))
E1, E2, E3 = ([Fraction(int(r == k)) for r in range(N)] for k in range(N))
assert all(apply(a, w) == [0, 0, 0] for a in K for w in (E1, E2))   # K kills W = span(e_1, e_2)
assert any(apply(a, E3) != [0, 0, 0] for a in K)                    # and not e_3
assert apply(Y, E2) == E1 and apply(Y, E1) == [0, 0, 0]              # y maps W into W and kills e_1

ALT = ("Two panels. Left: a large box L holding a smaller box K on its left. A dot a lies in K, and a dot y lies in L "
       "outside K. A dashed arrow from y ends at a dot [a, y] inside K. Right: a large box V holding a smaller box W. A "
       "curved arrow labeled y leaves W and comes back into W. A dot v in W carries the label yv = 0.")


@figure("a9-nsol-engel-induction", size=(FULL, 1.9), panels=2, alt=ALT)
def engel(left, right):
    left.rounded_rect(0, 0, 2.3, 1.5, 0.1, fill=tint("accent", 0.92), color="accent", width=0.6)
    left.rounded_rect(0.15, 0.15, 1.25, 1.2, 0.08, fill=tint("accent", 0.75), color="accent", width=0.6)
    left.label((2.15, 1.35), "L", pos="center", size="footnotesize")
    left.label((0.3, 1.05), "K", pos="center", size="footnotesize")
    left.point((0.55, 0.75), "a", pos="left", color="ink")
    left.point((0.85, 0.4), "[a, y]", pos="below", color="ink")
    left.point((1.85, 0.75), "y", pos="right", color="ink")
    left.arrow((1.8, 0.7), (0.92, 0.43), color="ink", width=0.6, dash="dashed")

    right.rounded_rect(0, 0, 2.3, 1.5, 0.1, fill=tint("accent", 0.92), color="accent", width=0.6)
    right.rounded_rect(0.15, 0.15, 1.25, 1.2, 0.08, fill=tint("accent", 0.75), color="accent", width=0.6)
    right.label((2.15, 1.35), "V", pos="center", size="footnotesize")
    right.label((0.3, 1.05), "W", pos="center", size="footnotesize")
    right.arc((1.15, 0.68), 0.32, -110, 110, color="ink", width=0.6, arrow="->")
    right.label((1.5, 0.68), "y", pos="right", size="footnotesize")
    right.point((0.6, 0.5), "v", pos="left", color="ink")
    right.label((0.65, 0.5), "yv = 0", pos="right", size="footnotesize")
