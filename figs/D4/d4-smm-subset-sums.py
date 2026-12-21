"""D4, Chapter 3, fig:smm-subset-sums. Sets with distinct subset sums and small largest elements.

Panel (a) draws, for k = 1, ..., 6, the set of Conway and Guy with k elements, as dots on a line from 0 to 24. The
largest elements are 1, 2, 4, 7, 13 and 24, the least possible values that the search alg:smm-subset-sums finds.
Panel (b) draws the 16 subset sums of {3, 5, 6, 7} on a line from 0 to 21. The program checks that each set has
distinct subset sums, that no set with k elements and a smaller largest element has them (by a search over all
subsets of {1, ..., n - 1} for each k), and that 6 of the 22 numbers from 0 to 21 are not sums of {3, 5, 6, 7}.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

SETS = [[1], [1, 2], [2, 3, 4], [3, 5, 6, 7], [6, 9, 11, 12, 13], [11, 17, 20, 22, 23, 24]]


def sums(xs):
    out = [0]
    for x in xs:
        out = out + [s + x for s in out]
    return out


def distinct(xs):
    s = sums(xs)
    return len(set(s)) == len(s)


for k, xs in enumerate(SETS, 1):
    assert len(xs) == k and distinct(xs)
    assert not any(distinct(c) for c in combinations(range(1, max(xs)), k))
assert [max(xs) for xs in SETS] == [1, 2, 4, 7, 13, 24]
SUMS = sorted(sums([3, 5, 6, 7]))
MISSING = sorted(set(range(22)) - set(SUMS))
assert len(SUMS) == 16 == len(set(SUMS)) and max(SUMS) == 21 and MISSING == [1, 2, 4, 17, 19, 20]

ALT = ("Two panels. (a) Six rows of dots on a scale from 0 to 24, one for each k from 1 to 6: the sets {1}, {1, 2}, "
       "{2, 3, 4}, {3, 5, 6, 7}, {6, 9, 11, 12, 13} and {11, 17, 20, 22, 23, 24}. (b) The 16 subset sums of "
       "{3, 5, 6, 7} as dots on a scale from 0 to 21; the numbers 1, 2, 4, 17, 19 and 20 are hollow, since no subset "
       "has them as its sum.")


@figure("d4-smm-subset-sums", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1.4, 1), alt=ALT)
def subset_sums(a, b):
    a.axes(0, 24, 0.5, 6.5, xlabel="", ylabel="k", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[1, 2, 3, 4, 5, 6],
           origin=(0, 0.5), zero="")
    for k, xs in enumerate(SETS, 1):
        a.segment((0, k), (24, k), color="light", width=0.4)
        for x in xs:
            a.point((x, k), color="series1", r=2.0)
    a.caption = "sets with distinct subset sums"
    b.axes(0, 21, 0, 1, xlabel="", ylabel="", xticks=[0, 7, 14, 21], yticks=(), origin=(0, 0), zero="")
    for s in SUMS:
        b.point((s, 0.5), color="series1", r=2.0)
    for s in MISSING:
        b.point((s, 0.5), color="series1", hollow=True, r=2.0)
    b.caption = "the 16 sums of $\\{3, 5, 6, 7\\}$"
