"""A3, Chapter 11, fig:pres-reduction. A word reduced step by step, in two orders.

The word is a b a^-1 a b^-1 b^-1 b a. The program removes one pair x x^-1 at a time. On the left it always removes
the first pair, on the right the last pair. It checks that both orders end at the reduced word a a, as
thm:pres-reduced-unique says, and that a stack gives the same answer in one pass.
"""

from mhb.figlib import FULL, figure, tint

INV = {"a": "A", "A": "a", "b": "B", "B": "b"}
W = list("abAaBBba")


def pairs(w):
    return [i for i in range(len(w) - 1) if w[i + 1] == INV[w[i]]]


def steps(w, pick):
    out = []
    while True:
        ps = pairs(w)
        if not ps:
            out.append((w, None))
            return out
        i = pick(ps)
        out.append((w, i))
        w = w[:i] + w[i + 2:]


LEFT = steps(W, min)
RIGHT = steps(W, max)
assert LEFT[-1][0] == RIGHT[-1][0] == list("aa")
assert len(LEFT) == len(RIGHT) == 4

stack = []
for x in W:
    if stack and stack[-1] == INV[x]:
        stack.pop()
    else:
        stack.append(x)
assert stack == list("aa")

ALT = ("Two columns of words. Each starts with the word a b a-inverse a b-inverse b-inverse b a and removes one "
       "shaded pair of a letter and its inverse per row. The left column removes the first pair each time, the right "
       "column the last pair. After three steps both columns reach the reduced word a a.")


def tex(x):
    return x if x.islower() else x.lower() + "^{-1}"


def panel(c, rows):
    dx, dy = 0.42, 0.75
    for r, (w, i) in enumerate(rows):
        y = -r * dy
        x0 = -dx * (len(w) - 1) / 2
        if i is not None:
            c.rounded_rect(x0 + dx * i - 0.2, y - 0.22, x0 + dx * (i + 1) + 0.2, y + 0.24, 0.08,
                           color="series1", width=0.5, fill=tint("series1", 0.8))
        for j, x in enumerate(w):
            c.label((x0 + dx * j, y), tex(x), pos="center")
        if r + 1 < len(rows):
            c.arrow((0, y - 0.28), (0, y - dy + 0.28), color="muted", width=0.5)
    c.view(-1.9, 1.9, -0.75 * (len(rows) - 1) - 0.35, 0.35)


@figure("a3-pres-reduction", size=(FULL, 2.6), panels=2, alt=ALT)
def reduction(*cs):
    panel(cs[0], LEFT)
    panel(cs[1], RIGHT)
