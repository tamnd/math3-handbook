"""A14, Chapter 9, fig:jns-ultrafilter. The subsets of I = {1, 2, 3}, the family W of the sets that meet {1, 2},
shaded, and the ultrafilter of the sets that contain 1, in bold. Checked: W has the properties (i), (ii) and (iii) of
lem:jns-ultrafilter-inside, W is not a filter, the sets that contain 1 form an ultrafilter inside W, and so do the
sets that contain 2, while the sets that contain 3 do not lie in W."""

from itertools import combinations

from mhb.figlib import figure

I = frozenset({1, 2, 3})
SUBS = [frozenset(s) for k in range(4) for s in combinations(sorted(I), k)]
W = {s for s in SUBS if s & {1, 2}}
assert I in W
assert all(k in W for j in W for k in SUBS if j <= k)
assert all(j in W or k in W for j in SUBS for k in SUBS if j | k in W)
assert frozenset({1}) in W and frozenset({2}) in W and frozenset() not in W


def principal(i):
    return {s for s in SUBS if i in s}


assert principal(1) <= W and principal(2) <= W and not principal(3) <= W

ALT = ("The eight subsets of {1, 2, 3} as a cube: the empty set at the bottom, the three singletons above it, the "
       "three pairs above them, and {1, 2, 3} at the top. A shaded region covers the six sets that meet {1, 2}; it "
       "leaves out the empty set and {3}. The four sets that contain 1 and the lines between them are bold.")

POS = {(): (0, 0), (1,): (-1, 1), (2,): (0, 1), (3,): (1, 1), (1, 2): (-1, 2), (1, 3): (0, 2), (2, 3): (1, 2),
       (1, 2, 3): (0, 3)}


def name(s):
    return r"\varnothing" if not s else r"\{" + ", ".join(map(str, sorted(s))) + r"\}"


@figure("a14-jns-ultrafilter", size=(3.0, 2.2), alt=ALT)
def ultrafilter(c):
    c.region([(-1.4, 0.65), (0.35, 0.65), (1.4, 1.7), (1.4, 2.35), (0, 3.4), (-1.4, 2.35)], color="series1")
    up = principal(1)
    for s in SUBS:
        for t in SUBS:
            if s < t and len(t) == len(s) + 1:
                bold = s in up and t in up
                c.segment(POS[tuple(sorted(s))], POS[tuple(sorted(t))], width=1.4 if bold else 0.5,
                          color="ink" if bold else "muted")
    for s in SUBS:
        p = POS[tuple(sorted(s))]
        side = "left" if p[0] < 0 else "right" if p[0] > 0 else ("below" if not s else "above" if len(s) == 3
                                                                 else "right")
        c.point(p, label=name(s), pos=side, r=2.2 if s in up else 1.6, size="scriptsize")
