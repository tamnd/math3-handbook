"""D7, Chapter 6, fig:sset-littlewood-offord. The 32 sums of five numbers on the line, with an open interval.

The method: all sums are computed as integers in tenths, equal sums are stacked, and the best open interval of length
1 is found by a scan over all intervals that start a little below a sum. The program checks the numbers 10 and 8.
"""

from mhb.figlib import FULL, figure

A = (10, 11, 12, 13, 14)
B = (10, 13, 14, 17, 19)


def sums(xs):
    return sorted(sum(x for i, x in enumerate(xs) if m >> i & 1) for m in range(32))


def best(ss):
    """The largest number of sums in an open interval of length 10: sums s with a <= s <= a + 9."""
    return max(sum(a <= s <= a + 9 for s in ss) for a in ss)


SA, SB = sums(A), sums(B)
assert best(SA) == 10 and best(SB) == 8
assert [s for s in SA if 19 < s < 29] == [s for s in SA if 21 <= s <= 27] and sum(19 < s < 29 for s in SA) == 10
assert [s for s in SB if 40.5 < s < 50.5] == [41, 42, 43, 44, 46, 46, 49, 50]
ALT = ("Two number lines from 0 to 7.5 with 32 points each for the sums of five numbers. Above, for 1, 1.1, 1.2, 1.3, "
       "1.4, the sums form groups of 1, 5, 10, 10, 5, 1 points, and the shaded interval from 1.9 to 2.9 contains one "
       "group of 10. Below, for 1, 1.3, 1.4, 1.7, 1.9, the sums are spread out, and the shaded interval from 4.05 to "
       "5.05 contains 8 points.")


@figure("d7-sset-littlewood-offord", size=(FULL, 2.6), panels=2, cols=1, alt=ALT)
def both(a, b):
    for c, ss, lo, cap in ((a, SA, 1.9, "10 sums in the interval"), (b, SB, 4.05, "8 sums in the interval")):
        c.region([(lo, 0), (lo + 1, 0), (lo + 1, 0.95), (lo, 0.95)], color="accent")
        c.number_line(0, 7.5, step=0.5, every=2)
        for t in (lo, lo + 1):
            c.segment((t, 0), (t, 0.95), color="accent", dash="dashed", width=0.8)
        seen = {}
        for s in ss:
            seen[s] = seen.get(s, 0) + 1
            inside = lo < s / 10 < lo + 1
            c.point((s / 10, 0.16 + 0.26 * (seen[s] - 1)), r=1.9, color="accent" if inside else "ink")
        assert max(seen.values()) <= 3
        c.caption = cap
