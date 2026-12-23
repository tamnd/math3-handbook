"""G17, Chapter 7, fig:amen-pieces.

Left: the four sets W(s) of the reduced words that begin with s. Right: W(a) and the moved set aW(a^-1), which is the set
of all reduced words that do not begin with a. The program computes the moved set with words and checks this.
"""

from mhb.figlib import FULL, figure

DEPTH, SHRINK = 4, 0.47
STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}
COLOR = {"a": "series1", "A": "series2", "b": "series3", "B": "series4"}

POS, LEVEL, step = {"": (0.0, 0.0)}, [""], 1.0
for _ in range(DEPTH + 1):
    new = []
    for w in LEVEL:
        for s, (i, j) in STEP.items():
            if not w or s != w[-1].swapcase():
                POS[w + s] = (POS[w][0] + step * i, POS[w][1] + step * j)
                new.append(w + s)
    LEVEL, step = new, step * SHRINK
MOVED = {w[1:] for w in POS if w[:1] == "A"}    # a times w, for the words w that begin with a^-1
SHOWN = [w for w in POS if len(w) <= DEPTH]
assert {w for w in SHOWN if w in MOVED} == {w for w in SHOWN if w[:1] != "a"}
ALT = ("Two copies of a tree with four branches at the middle point. On the left each branch has its own colour, and the "
       "middle point is hollow. On the right the branch to the right has one colour, and all the rest, with the middle "
       "point, has the second colour.")


@figure("g17-amen-pieces", size=(FULL, 2.6), panels=2, share=True, alt=ALT)
def pieces(a, b):
    size = max(POS[w][0] for w in SHOWN) * 1.02
    for c, right in ((a, False), (b, True)):
        c.view(-size, size, -size, size)
        for w in SHOWN:
            if w:
                key = w[0] if not right or w[0] == "a" else "A"
                first = len(w) == 1 and (not right or w == "a")
                c.path([POS[w[:-1]], POS[w]], color="muted" if first else COLOR[key], width=(0.6 if first else 1.1, 1.0, 0.8, 0.6)[len(w) - 1],
                       dash="dashed" if first else "solid")
        for w in SHOWN:
            if w and len(w) < DEPTH:
                c.point(POS[w], color=COLOR[w[0] if not right or w[0] == "a" else "A"], r=(2.0, 1.6, 1.1)[len(w) - 1])
        c.point((0, 0), color=COLOR["A"] if right else "ink", hollow=not right, r=2.2)
    d = 1.12
    a.label((d, 0.52), "W(a)", pos="center", color=COLOR["a"], size="footnotesize")
    a.label((-d, 0.52), "W(a^{-1})", pos="center", color=COLOR["A"], size="footnotesize")
    a.label((0.72, 1.35), "W(b)", pos="center", color=COLOR["b"], size="footnotesize")
    a.label((0.78, -1.35), "W(b^{-1})", pos="center", color=COLOR["B"], size="footnotesize")
    b.label((d, 0.52), "W(a)", pos="center", color=COLOR["a"], size="footnotesize")
    b.label((-d, 0.62), "a\\,W(a^{-1})", pos="center", color=COLOR["A"], size="footnotesize")
