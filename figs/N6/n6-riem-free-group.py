"""N6, Chapter 1, fig:riem-free-group. The free group on a and b, cut in four and put back together as two.

The reduced words of length at most 4 are drawn as a tree: from a word w the edge to wa goes right, to wa^-1 left,
to wb up and to wb^-1 down, and the edges at depth d have length 2^(1-d).
(a) The words that start with a, a^-1, b, b^-1 form the pieces W(a), W(a^-1), W(b), W(b^-1); the empty word e is
the centre.
(b) Multiply the piece W(a^-1) on the left by a: a a^-1 w = w, so aW(a^-1) is every word that does not start with a.
Together with W(a) it is the whole group.

The program builds the words, checks the counts 1 + 4 + 12 + 36 + 108 = 161, and checks that W(a) and aW(a^-1)
are disjoint and cover all words of length at most 3.
"""

from mhb.figlib import FULL, figure

INV = {"a": "A", "A": "a", "b": "B", "B": "b"}
STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}
COL = {"a": "series1", "A": "series2", "b": "series3", "B": "series4"}


def words(n):
    out, layer = [""], [""]
    for _ in range(n):
        layer = [w + s for w in layer for s in "aAbB" if not w or s != INV[w[-1]]]
        out += layer
    return out


def times_a(w):
    return w[1:] if w.startswith("A") else "a" + w


def pos(w):
    x, y = 0.0, 0.0
    for d, s in enumerate(w):
        dx, dy = STEP[s]
        x, y = x + dx * 2.0 ** (-d), y + dy * 2.0 ** (-d)
    return (x, y)


WS = words(4)
assert len(WS) == 161 and len(set(WS)) == 161
SHIFT = {times_a(w) for w in WS if w.startswith("A")}
assert not any(w.startswith("a") for w in SHIFT)
assert {w for w in WS if len(w) <= 3} <= SHIFT | {w for w in WS if w.startswith("a")}
ALT = ("Two copies of a tree drawn in a cross shape, branching four ways and halving at each level. Left: the four "
       "arms are in four colours, the pieces W(a), W(a inverse), W(b), W(b inverse), around the centre e. Right: "
       "the right arm W(a) keeps its colour and everything else, the centre and the other three arms, is in a "
       "second colour, the piece a W(a inverse).")


@figure("n6-riem-free-group", size=(FULL * 0.9, 2.5), panels=2, share=True, aspect="equal", alt=ALT)
def free_group(a, b):
    for p in (a, b):
        for w in WS[1:]:
            p.segment(pos(w[:-1]), pos(w), color="light", width=0.5)
    for w in WS[1:]:
        r = 1.6 - 0.25 * len(w)
        a.point(pos(w), color=COL[w[0]], r=r)
        b.point(pos(w), color="series1" if w.startswith("a") else "series2", r=r)
    a.point((0, 0), "e", color="ink", r=1.6, pos="below right")
    b.point((0, 0), color="series2", r=1.6)
    for s, name, where in [("a", "W(a)", "right"), ("A", "W(a^{-1})", "left"), ("b", "W(b)", "above"),
                           ("B", "W(b^{-1})", "below")]:
        a.label((STEP[s][0] * 1.97, STEP[s][1] * 1.97), name, pos=where, color=COL[s], size="footnotesize", gap=3)
    b.label((1.97, 0), "W(a)", pos="right", color="series1", size="footnotesize", gap=3)
    b.label((-1.97, 0), "aW(a^{-1})", pos="left", color="series2", size="footnotesize", gap=3)
    a.caption = "four pieces"
    b.caption = r"$W(a) \cup aW(a^{-1})$ is everything"
