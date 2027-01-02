"""G27, Chapter 4, fig:covd-epsilon-map. A band over a zigzag and its vertical projection, from ex:covd-band.

The zigzag is g(s) = min over k of |s - 2k| on [0, 4], and the band X is the set of the points (s, u) with
|u - g(s)| <= w, here with w = 0.2. (a) The band X and the graph Gamma of g. (b) The map f(s, u) = (s, g(s)) sends each
vertical segment of X to one point of Gamma. The program checks that each drawn fibre is a vertical segment of
length 2w that contains its image point.
"""

from mhb.figlib import FULL, figure, tint

W = 0.2


def g(s):
    return min(abs(s - 2 * k) for k in range(3))


S = [k / 100 for k in range(401)]
assert g(0) == 0 and g(1) == 1 and g(2) == 0 and g(3) == 1 and g(4) == 0
BAND = [(s, g(s) + W) for s in S] + [(s, g(s) - W) for s in reversed(S)]
FIBRES = [0.5, 1.3, 2.6, 4.0]
for s in FIBRES:
    lo, hi = (s, g(s) - W), (s, g(s) + W)
    assert abs((hi[1] - lo[1]) - 2 * W) < 1e-12 and lo[1] < g(s) < hi[1]

ALT = ("Two panels. (a) A shaded band of constant vertical width around a zigzag line that rises and falls twice; "
       "the band is labelled X and the line Gamma. (b) The same band and line, with four vertical segments of the "
       "band drawn thick. Each segment is one fibre of the vertical projection f and has a dot where it crosses the "
       "line; a brace beside the last segment, at the right end of the band, marks its length 2w.")


@figure("g27-covd-epsilon-map", size=(FULL * 0.9, 1.45), panels=2, alt=ALT)
def plot(a, b):
    for c in (a, b):
        c.path(BAND, color="series1", width=0.6, closed=True, fill=tint("series1", 0.8))
        c.curve([(s, g(s)) for s in S], color="series2", width=1.2)
        c.view(-0.2, 4.5, -0.6, 1.5)
    a.label((1.0, 1.0 + W), "X", pos="above", color="series1", size="scriptsize")
    a.label((4, g(4)), r"\Gamma", pos="right", color="series2", size="scriptsize")
    for s in FIBRES:
        b.segment((s, g(s) - W), (s, g(s) + W), color="series3", width=2.0)
        b.point((s, g(s)), r=1.6)
    s = FIBRES[3]
    b.brace((s + 0.06, g(s) + W), (s + 0.06, g(s) - W), "2w", size="scriptsize")
    b.label((FIBRES[2], g(FIBRES[2]) - W), "f^{-1}(y)", pos="below right", color="series3", size="scriptsize")
