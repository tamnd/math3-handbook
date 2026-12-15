"""S20, Chapter 7, fig:rcs-hanoi (01-rcs-rules.md).

The plan for n + 1 discs in four panels. Three pegs at x = 0, 3, 6. The largest disc is 2.6 wide. The top n discs are
drawn as three thinner discs (widths 2.0, 1.6, 1.2) with the label n. (a) All on peg 1. (b) The n discs on peg 2.
(c) The largest disc on peg 3. (d) All on peg 3.
"""
from mhb.figlib import FULL, figure

PEGS = (0.0, 3.0, 6.0)
H = 0.3
SMALL = (2.0, 1.6, 1.2)
assert all(w < 2.6 for w in SMALL) and SMALL == tuple(sorted(SMALL, reverse=True))
STATES = [(0, 0), (0, 1), (2, 1), (2, 2)]   # (peg of the largest disc, peg of the top n discs)


def disc(c, x, y, w, k):
    c.region([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + H), (x - w / 2, y + H)], color="accent", k=k,
             edge="ink", width=0.5)


def draw(c, big, top):
    c.segment((-1.6, 0), (7.6, 0), color="ink")
    for x in PEGS:
        c.segment((x, 0), (x, 1.6), color="muted", width=1.2)
    disc(c, PEGS[big], 0, 2.6, 0.4)
    y = H if top == big else 0
    for w in SMALL:
        disc(c, PEGS[top], y, w, 0.8)
        y += H
    c.label((PEGS[top] + SMALL[-1] / 2, y - H / 2), "n", pos="right", size="footnotesize")


@figure("s20-rcs-hanoi", size=(FULL * 0.9, 1.8), panels=4, cols=2, alt="Four pictures of three pegs. In the first, a large dark disc lies on the left peg with a stack of n lighter discs on it. In the second, the stack of n discs is on the middle peg and the large disc is alone on the left peg. In the third, the large disc has moved to the right peg. In the fourth, the stack of n discs lies on the large disc on the right peg.")
def hanoi(a, b, c, d):
    for cv, (big, top) in zip((a, b, c, d), STATES):
        draw(cv, big, top)
    a.caption = "the start"
    b.caption = "after $M_n$ moves"
    c.caption = "after one more move"
    d.caption = "after $M_n$ more moves"
