r"""G17, Chapter 6, fig:bsth-opening.

Three trees with an action, and below each the quotient graph. Left: Z on a line. Middle: F_2 on its Cayley graph,
computed from the reduced words with 1 to 4 letters. Right: D_infinity on the subdivided line.
"""

from mhb.figlib import FULL, figure

STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}
LENGTH = [0.95, 0.48, 0.24, 0.12]

words, LAYERS = [""], []
for _ in LENGTH:
    words = [w + c for w in words for c in STEP if not w or w[-1] != c.swapcase()]
    LAYERS.append(words)
assert [len(x) for x in LAYERS] == [4, 12, 36, 108]


def place(word):
    x = y = 0.0
    for c, d in zip(word, LENGTH):
        x, y = x + d * STEP[c][0], y + d * STEP[c][1]
    return (x, y)


ALT = ("Three trees in a row, with an arrow down from each to a smaller graph. Left: a line with vertices, and below it one "
       "vertex with one loop. Middle: a tree with four edges at each vertex, and below it one vertex with two loops. "
       "Right: a line on which filled and hollow vertices alternate, and below it one edge with a filled and a hollow "
       "end.")
LOW = -2.75


@figure("g17-bsth-opening", size=(FULL, 2.75), panels=3, share=True, alt=ALT)
def opening(a, b, c):
    for canvas in (a, b, c):
        canvas.view(-2.05, 2.05, -3.3, 2.0)
        canvas.arrow((0, -2.0), (0, -2.4) if canvas is not b else (0, -2.4), color="muted")
    # Z on a line
    a.path([(-2.0, 0), (2.0, 0)], color="ink", width=0.9)
    for k in range(-2, 3):
        a.point((0.8 * k, 0), str(k), pos="below", r=2.0)
        if k < 2:
            a.arrow((0.8 * k, 0), (0.8 * k + 0.5, 0), color="ink", width=0.9)
    a.circle((0, LOW - 0.1), 0.32, color="accent", width=1.3)
    a.point((-0.32, LOW - 0.1), color="ink", r=2.0)
    # F_2 on its Cayley graph
    for depth, layer in enumerate(LAYERS):
        for w in layer:
            b.path([place(w[:-1]), place(w)], color="ink", width=[1.0, 0.8, 0.6, 0.4][depth])
    b.point((0, 0), "1", pos="above right", r=2.0)
    for g, pos in (("a", "above right"), ("b", "above right")):
        b.point(place(g), g, pos=pos, r=1.7)
    for sign in (-1, 1):
        b.circle((sign * 0.32, LOW - 0.1), 0.32, color="accent", width=1.3)
    b.point((0, LOW - 0.1), color="ink", r=2.0)
    b.label((-0.64, LOW - 0.1), "b", pos="left")
    b.label((0.64, LOW - 0.1), "a", pos="right")
    # D_infinity on the subdivided line: x -> -x and x -> 1 - x
    c.path([(-2.0, 0), (2.0, 0)], color="ink", width=0.9)
    for k in range(-3, 5):
        x = 1.0 * (k / 2) - 0.25
        c.point((x, 0), color="ink", hollow=k % 2 != 0, r=2.0)
        if k in (0, 1, 2):
            c.label((x, 0), {0: "0", 1: r"\frac{1}{2}", 2: "1"}[k], pos="below", gap=4)
    c.path([(-0.5, LOW - 0.1), (0.5, LOW - 0.1)], color="accent", width=1.3)
    c.point((-0.5, LOW - 0.1), r"\mathbb{Z}/2", pos="below", r=2.0, gap=4)
    c.point((0.5, LOW - 0.1), r"\mathbb{Z}/2", pos="below", hollow=True, r=2.0, gap=4)
    a.caption = r"$\mathbb{Z}$"
    b.caption = r"$F_2$"
    c.caption = r"$D_\infty$"
