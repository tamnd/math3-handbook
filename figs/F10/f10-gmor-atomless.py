"""F10, Chapter 7, fig:gmor-atomless. Regular open sets of the line have no atom.

An open set is a finite union of open intervals with rational ends, kept as a sorted list of pairs. Its closure is
the union of the closed intervals, merged where they touch; the interior of that closure is the merged list read as
open intervals. The program checks that the regular open join of (0, 1) and (1, 2), the interior of the closure of
their union, is (0, 2), and that (0, 1), (0, 1/2), (0, 1/4), (0, 1/8), (0, 1/16) are regular, nonzero, and each
strictly inside the one before.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure


def int_closure(intervals):
    """The interior of the closure of a finite union of open intervals (a, b) with a < b."""
    out = []
    for a, b in sorted(intervals):
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


JOIN = int_closure([(Q(0), Q(1)), (Q(1), Q(2))])
assert JOIN == [(Q(0), Q(2))]
CHAIN = [(Q(0), Q(1, 2 ** k)) for k in range(5)]
for k, I in enumerate(CHAIN):
    assert int_closure([I]) == [I] and I[0] < I[1]
    if k:
        assert CHAIN[k - 1][0] <= I[0] and I[1] < CHAIN[k - 1][1]

ALT = ("Two rows over the interval from 0 to 2. In the upper row, the open intervals from 0 to 1 and from 1 to 2 are "
       "thin bars with a gap at 1, and below them one thick bar from 0 to 2, their join. In the lower row, bars from "
       "0 to 1, 0 to one half, 0 to one quarter, and so on, each shorter than the one before.")


@figure("f10-gmor-atomless", size=(FULL * 0.85, 2.2), panels=2, share=False, alt=ALT)
def atomless(a, b):
    a.view(-0.3, 2.4, -1.1, 0.6)
    for lo, hi in ((0.0, 1.0), (1.0, 2.0)):
        a.segment((lo + 0.02, 0.0), (hi - 0.02, 0.0), color="ink", width=1.4)
        a.point((lo, 0.0), hollow=True, r=1.4)
        a.point((hi, 0.0), hollow=True, r=1.4)
    lo, hi = (float(t) for t in JOIN[0])
    a.segment((lo + 0.02, -0.7), (hi - 0.02, -0.7), color="accent", width=2.4)
    a.point((lo, -0.7), hollow=True, r=1.4, color="accent")
    a.point((hi, -0.7), hollow=True, r=1.4, color="accent")
    for t in (0, 1, 2):
        a.label((t, 0.0), str(t), pos="above", size="footnotesize", gap=4)
    a.caption = "$(0, 1) \\vee (1, 2) = (0, 2)$"
    b.view(-0.3, 1.3, -1.3, 0.4)
    for k, (lo, hi) in enumerate(CHAIN):
        y = -0.28 * k
        b.segment((float(lo), y), (float(hi), y), color="accent" if k else "ink", width=1.8)
    b.label((0.0, 0.0), "0", pos="above", size="footnotesize", gap=4)
    b.label((1.0, 0.0), "1", pos="above", size="footnotesize", gap=4)
    b.caption = "$(0, 1) \\supset (0, \\tfrac12) \\supset (0, \\tfrac14) \\supset \\cdots$"
