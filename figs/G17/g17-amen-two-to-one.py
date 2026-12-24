"""G17, Chapter 7, fig:amen-two-to-one.

The map of F_2 that removes the last letter of a reduced word. An arrow goes from y to its value. Two arrows into each
vertex are thick. The program checks that each word is the value of three longer words, and 1 of four.
"""

from mhb.figlib import WIDE, figure

DEPTH, SHRINK = 4, 0.47
STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}

POS, LEVEL, step, KIDS = {"": (0.0, 0.0)}, [""], 1.0, {}
for _ in range(DEPTH):
    new = []
    for w in LEVEL:
        KIDS[w] = [w + s for s in STEP if not w or s != w[-1].swapcase()]
        for y in KIDS[w]:
            i, j = STEP[y[-1]]
            POS[y] = (POS[w][0] + step * i, POS[w][1] + step * j)
        new += KIDS[w]
    LEVEL, step = new, step * SHRINK
assert len(KIDS[""]) == 4 and all(len(k) == 3 for w, k in KIDS.items() if w)
# two arrows for each vertex: the first two of its longer words that do not go on in the old direction, if there are two
THICK = {y for w, k in KIDS.items() for y in sorted(k, key=lambda y: y[-1:] == w[-1:])[:2]}
assert all(sum(y in THICK for y in k) == 2 for k in KIDS.values())
ALT = ("A tree with four edges at each point. The edges are arrows towards the middle, and the short edges at the "
       "rim are drawn without a head. At each point two of the arrows that come from outside are thick, and the "
       "others are thin and grey.")


@figure("g17-amen-two-to-one", size=(WIDE, 3.3), alt=ALT)
def two_to_one(c):
    size = max(x for x, _ in POS.values()) * 1.02
    c.view(-size, size, -size, size)
    for y, p in POS.items():
        if y:
            q, n = POS[y[:-1]], len(y)
            cut = 0.0 if n > 3 else 0.05 * SHRINK ** (n - 1)
            end = (q[0] + cut * (p[0] - q[0]) / SHRINK ** (n - 1), q[1] + cut * (p[1] - q[1]) / SHRINK ** (n - 1))
            thick = y in THICK
            c.path([p, end], color="accent" if thick else "muted", width=(1.6 if n < 4 else 1.1) if thick else 0.5,
                   arrow="->" if n < 4 else "")
    for y, p in POS.items():
        if len(y) < DEPTH:
            c.point(p, color="ink", r=(2.3, 1.9, 1.5, 1.1)[len(y)])
    c.label(POS[""], "1", pos="above right")
    for w in ("a", "b"):
        c.label(POS[w], w, pos="above right", size="footnotesize")
