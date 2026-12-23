"""N16, Chapter 12, fig:flr-free. The free group on a and b as W(a) and aW(A), and as W(b) and bW(B), with A and B for
the inverse letters, on the 161 words with at most 4 letters.

From a word w the edge to wa goes right and the edge to wb goes up. A drawing without data. The program asserts that in
each panel each word is in exactly one of the two sets.
"""

from mhb.figlib import FULL, figure

INV = {"a": "A", "A": "a", "b": "B", "B": "b"}
DIR = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}
RATIO, RADIUS = 0.47, 4
PLACE, EDGES, last = {"": (0.0, 0.0)}, [], [""]
for level in range(RADIUS):
    new = []
    for w in last:
        for x, (dx, dy) in DIR.items():
            if w and INV[w[-1]] == x:
                continue
            p = PLACE[w]
            q = (p[0] + dx * RATIO**level, p[1] + dy * RATIO**level)
            PLACE[w + x] = q
            EDGES.append((w, w + x))
            new.append(w + x)
    last = new
assert len(PLACE) == 161


def times(x, w):
    return w[1:] if w and INV[x] == w[0] else x + w


def first(x):
    return {w for w in PLACE if w.startswith(x)}


SETS = {}
for x in "ab":
    # w is in xW(X) exactly if Xw starts with X
    moved = {w for w in PLACE if times(INV[x], w).startswith(INV[x])}
    assert not first(x) & moved and first(x) | moved == set(PLACE)
    SETS[x] = first(x)
assert len(SETS["a"]) == len(SETS["b"]) == 40

ALT = ("The same tree with four branches at its center, twice. Left, the 40 points of the right branch are dark and "
       "all other points are light. Right, the 40 points of the upper branch are dark and all other points are light.")


@figure("n16-flr-free", size=(FULL * 0.95, 2.6), panels=2, alt=ALT)
def free(left, right):
    for s, x, inv in ((left, "a", "A"), (right, "b", "B")):
        dark = SETS[x]
        for v, w in EDGES:
            s.segment(PLACE[v], PLACE[w], color="accent" if v in dark else "muted", width=0.5)
        for w, p in PLACE.items():
            if w in dark:
                s.point(p, color="accent", r=1.5)
            else:
                s.point(p, color="muted", hollow=True, r=1.3)
        s.label((1.25, 1.35) if x == "a" else (0.95, 1.35), f"W({x})", color="accent", pos="center",
                size="footnotesize")
        s.label((-1.15, 1.35), f"{x}W({x}^{{-1}})", color="ink", pos="center", size="footnotesize")
