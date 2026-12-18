"""N6, Chapter 13, fig:haus-delta. Cutting a curve into pieces of small diameter.

The curve is the graph of g(x) = 0.25 sin(3x) + 0.08 sin(11x) over [0, 3], sampled at 1201 points. For a bound
delta, the program walks along the curve from the left end and cuts it greedily: each piece is the longest run of
sample points whose diameter (the largest distance between two of its points) is at most delta. The pieces cover the
curve and each has diameter at most delta, so the sum of their diameters is an upper bound for H^1_delta of the
curve (def:haus-measure). Left: the pieces for delta = 0.5 in two alternating colours, with dots at the cuts, at
equal scales on the axes. Right: the sum of the diameters against delta, on a logarithmic scale from delta = 1 down
to delta = 0.01, and the length of the curve (the length of the sampled polyline, about 3.737), dashed.

The program checks that every piece has diameter at most delta, that every sum is at most the length (a piece is no
wider than its length along the curve), and that the sum for delta = 0.01 lies within 0.5 percent of the length.
"""

import math

from mhb.figlib import FULL, figure

M = 1200
PTS = [(3 * i / M, 0.25 * math.sin(9 * i / M) + 0.08 * math.sin(33 * i / M)) for i in range(M + 1)]
L = sum(math.dist(PTS[i], PTS[i + 1]) for i in range(M))
assert 3.73 < L < 3.74


def diam(run):
    return max(math.dist(p, q) for i, p in enumerate(run) for q in run[i + 1:]) if len(run) > 1 else 0.0


def cut(delta):
    """Greedy pieces; the diameter of a run is updated from the distances of its new point to the old ones."""
    pieces, start = [], 0
    while start < M:
        d, end = 0.0, start
        while end < M:
            dn = max(d, max(math.dist(PTS[end + 1], PTS[j]) for j in range(start, end + 1)))
            if dn > delta:
                break
            d, end = dn, end + 1
        pieces.append((start, end, d))
        start = end
    return pieces


DELTAS = [10 ** (-e / 6) for e in range(0, 13)]
SUMS = []
for delta in DELTAS:
    ps = cut(delta)
    assert all(d <= delta + 1e-12 for _, _, d in ps)
    SUMS.append(sum(d for _, _, d in ps))
    assert SUMS[-1] <= L + 1e-9
assert abs(SUMS[-1] - L) / L < 0.005
PIECES = cut(0.5)
for a, b, d in PIECES:
    assert abs(diam(PTS[a:b + 1:5] + [PTS[b]]) - d) < 0.02

ALT = ("Two panels. Left: a wavy curve cut into a few pieces in two alternating colours, with dots where the "
       "pieces meet. Right: points for the sum of the diameters of the pieces against the bound delta. The axis "
       "of delta is logarithmic and runs from 1 on the left to 0.01 on the right. The points mostly rise towards"
       " a dashed horizontal line at the length of the curve.")


@figure("n6-haus-delta", size=(FULL, 1.9), panels=2, share=False, ratios=(1.15, 1), aspect="auto", alt=ALT)
def delta_fig(a, b):
    for i, (s, e, _) in enumerate(PIECES):
        a.path(PTS[s:e + 1:4] + [PTS[e]], color="series1" if i % 2 == 0 else "series2", width=1.3)
    for s, _, _ in PIECES[1:]:
        a.point(PTS[s])
    a.point(PTS[0])
    a.point(PTS[-1])
    a.aspect = "equal"
    a.view(-0.1, 3.1, -0.5, 0.5)
    a.caption = rf"{len(PIECES)} pieces of diameter at most $0.5$"
    xs = [-math.log10(d) for d in DELTAS]
    b.axes(0, 2.1, 2.5, 3.9, xlabel=r"\delta", ylabel="", xticks=[0, 1, 2], xticklabels=["1", "0.1", "0.01"],
           yticks=[3.0, 3.5], yticklabels=["3", "3.5"], origin=(0, 2.5), over=0.15, zero="")
    b.segment((0, L), (2.1, L), color="muted", width=0.6, dash="dashed")
    b.label((2.1, L), r"\text{length}", pos="above", size="footnotesize")
    b.path(list(zip(xs, SUMS)), color="series1", width=0.6)
    for x, y in zip(xs, SUMS):
        b.point((x, y), color="series1", r=1.3)
    b.caption = r"sum of the diameters"
