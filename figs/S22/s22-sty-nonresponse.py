"""S22, Chapter 1, fig:sty-nonresponse.

The share p of a group that would answer yes, when a fraction r of the group answers and 41% of those who answer say
yes. Then p = 0.41 r + (1 - r) q, where q is the unknown share among those who do not answer, so p lies from 0.41 r
(q = 0) to 0.41 r + 1 - r (q = 1). At the response rate r = 0.24 of the Literary Digest the band runs from about
0.10 to about 0.86.
"""
from mhb.figlib import WIDE, figure

PR = 0.41
lo = lambda r: PR * r                    # noqa: E731
hi = lambda r: PR * r + 1 - r            # noqa: E731
R0 = 0.24
assert round(lo(R0), 4) == 0.0984 and round(hi(R0), 4) == 0.8584
assert abs(hi(1) - lo(1)) < 1e-12


@figure("s22-sty-nonresponse", size=(WIDE, 2.5), alt="A band in the square with the response rate r from 0 to 1 across and the share p from 0 to 1 up. The band is bounded below by the line p = 0.41 r and above by the line p = 0.41 r + 1 - r, so it starts as the whole interval from 0 to 1 at r = 0 and closes to the point 0.41 at r = 1. A vertical segment at r = 0.24 marks the band from 0.10 to 0.86.")
def nonresponse(c):
    c.axes(0, 1, 0, 1, xlabel="r", ylabel="p", xticks=[0.24, 0.5, 1], yticks=[0.41, 1],
           xticklabels=["0.24", "0.5", "1"], yticklabels=["0.41", "1"], zero="0")
    c.region([(0, 0), (1, lo(1)), (0, 1)], k=0.85)
    c.segment((0, 0), (1, lo(1)), color="accent", width=1.0)
    c.segment((0, 1), (1, hi(1)), color="accent", width=1.0)
    c.helper((1, 0), (1, lo(1)))
    c.helper((0, PR), (1, PR))
    c.segment((R0, lo(R0)), (R0, hi(R0)), color="ink", width=1.2)
    c.point((R0, lo(R0)), "0.10", pos="above left")   # in the band: below the dot is the r-axis
    c.point((R0, hi(R0)), "0.86", pos="above right")
