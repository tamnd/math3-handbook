"""G26, Chapter 4, fig:fltc-region. The pairs (V, F) of numbers of vertices and facets of polytopes of dimension 3.

By the theorem of Section 4.6 a pair (V, F) occurs exactly if F <= 2V - 4 and V <= 2F - 4. The program lists these
pairs with V, F <= 12, checks that there are 41 of them, and checks the construction of the text: for V <= F the
pyramid over a polygon with 2V - F - 1 >= 3 corners has the pair (2V - F, 2V - F), and F - V pyramids on triangular
facets, each of which adds (1, 2), lead to (V, F). For V > F the polar of the polytope for (F, V) gives (V, F). The
number of edges E = V + F - 2 is a whole number at each dot.
"""

from mhb.figlib import figure

PAIRS = [(v, f) for v in range(4, 13) for f in range(4, 13) if f <= 2 * v - 4 and v <= 2 * f - 4]
assert len(PAIRS) == 41
assert (4, 4) in PAIRS and (8, 12) in PAIRS and (12, 8) in PAIRS and (6, 8) in PAIRS and (5, 5) in PAIRS
assert (5, 7) not in PAIRS and (7, 5) not in PAIRS


def build(v, f):
    """The pair reached by the construction of the text, or None if it does not apply."""
    if v > f:
        r = build(f, v)
        return None if r is None else (r[1], r[0])
    m = 2 * v - f - 1  # the corners of the polygon at the bottom of the pyramid
    if m < 3:
        return None
    pv, pf = m + 1, m + 1
    for _ in range(f - v):
        pv, pf = pv + 1, pf + 2
    return pv, pf


for v, f in PAIRS:
    assert build(v, f) == (v, f)
    e = v + f - 2
    assert e >= 6 and 2 * e >= 3 * v and 2 * e >= 3 * f

ALT = ("A square grid of dots with V from 4 to 12 to the right and F from 4 to 12 upward. The dots fill a wedge that "
       "opens from the dot (4, 4) between two lines: the steep line F = 2V - 4 through (8, 12) and the flat line "
       "V = 2F - 4 through (12, 8). There are 41 dots, and no dot lies outside the wedge.")


@figure("g26-fltc-region", size=(3.4, 3.3), alt=ALT)
def region(c):
    c.view(-1.2, 14.2, -1.2, 14.0)
    c.axes(0, 12.6, 0, 12.6, xlabel="V", ylabel="F", xticks=[4, 8, 12], yticks=[4, 8, 12])
    c.region([(4, 4), (8, 12), (12, 12), (12, 8)], color="accent")
    c.segment((3.5, 3), (8.3, 12.6), color="muted", width=0.6)
    c.segment((3, 3.5), (12.6, 8.3), color="muted", width=0.6)
    c.scatter(PAIRS, color="ink", r=1.5)
    c.label((5.0, 10.6), "F = 2V - 4", pos="center")
    c.label((10.8, 5.0), "V = 2F - 4", pos="center")
