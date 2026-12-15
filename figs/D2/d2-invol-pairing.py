"""D2, Chapter 1, fig:invol-pairing. The subsets of {1, 2, 3, 4} with at most two elements, paired by the toggle of 4.

The signed set is the family of the 11 subsets S of [4] with |S| <= 2, with the sign (-1)^|S|. The involution adds 4
to S or removes it, when the result still has at most two elements, and fixes S otherwise. The method: the program
builds the family, applies the toggle, checks that it is an involution that reverses the sign off its fixed points,
that the fixed points are the three 2-subsets of [3], and that the signed sum 1 - 4 + 6 = 3 equals the signed count
of the fixed points, (-1)^2 C(3, 2) = 3. The sets without 4 are in the top row and the sets with 4 below them.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

N, M = 4, 2
FAMILY = [frozenset(s) for k in range(M + 1) for s in combinations(range(1, N + 1), k)]


def toggle(s):
    t = s ^ {N}
    return t if len(t) <= M else s


assert len(FAMILY) == 11
assert all(toggle(toggle(s)) == s for s in FAMILY)
assert all((-1) ** len(toggle(s)) == -(-1) ** len(s) for s in FAMILY if toggle(s) != s)
FIXED = [s for s in FAMILY if toggle(s) == s]
assert sorted(map(sorted, FIXED)) == [[1, 2], [1, 3], [2, 3]]
assert sum((-1) ** len(s) for s in FAMILY) == sum((-1) ** len(s) for s in FIXED) == 3

TOP = sorted([s for s in FAMILY if N not in s], key=lambda s: (len(s), sorted(s)))
GX = 0.78
ALT = ("Eleven sets of numbers. The top row holds the empty set, {1}, {2}, {3}, {1,2}, {1,3} and {2,3}; below each of "
       "the first four is the same set with 4 added, joined to it by a double arrow. The three sets {1,2}, {1,3} and {2,3} "
       "have no partner and are circled. Each set carries its sign, plus for an even size and minus for an odd size.")


def name(s):
    return r"\varnothing" if not s else r"\{" + ",".join(map(str, sorted(s))) + r"\}"


@figure("d2-invol-pairing", size=(FULL, 1.1), alt=ALT)
def pairing(c):
    for i, s in enumerate(TOP):
        p = (i * GX, 0.0)
        sign = "+" if len(s) % 2 == 0 else "-"
        col = "series1" if sign == "+" else "series2"
        c.label(p, name(s), pos="center", color=col)
        c.label((p[0] + 0.33, p[1] + 0.13), sign, pos="center", color=col, size="footnotesize")
        t = toggle(s)
        if t == s:
            c.circle(p, 0.25, color="ink", width=style.CTRL)
            continue
        q = (p[0], -0.75)
        tsign = "+" if len(t) % 2 == 0 else "-"
        tcol = "series1" if tsign == "+" else "series2"
        c.label(q, name(t), pos="center", color=tcol)
        c.label((q[0] + 0.33, q[1] + 0.13), tsign, pos="center", color=tcol, size="footnotesize")
        c.arrow((p[0], p[1] - 0.2), (q[0], q[1] + 0.2), color="muted", width=style.VECTOR, both=True)
    c.text((-0.55, 0.0), "without 4", pos="left", size="footnotesize", color="muted")
    c.text((-0.55, -0.75), "with 4", pos="left", size="footnotesize", color="muted")
