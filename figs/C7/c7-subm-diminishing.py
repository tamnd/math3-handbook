"""C7, Chapter 9, fig:subm-diminishing. The extra gain of one place for a small and for a large set of places.

Each place covers a square of four by four blocks. The program counts the new blocks: 13 after one place, 9 after two."""

from mhb.figlib import FULL, figure, tint

W, H = 9, 6
CORNER = {"p": (0, 1), "q": (5, 2), "e": (3, 0)}


def square(name):
    x, y = CORNER[name]
    return {(x + i, y + j) for i in range(4) for j in range(4)}


def cover(names):
    return set().union(*[square(n) for n in names]) if names else set()


def new(names):
    return square("e") - cover(names)


assert cover("pqe") <= {(x, y) for x in range(W) for y in range(H)}
assert (len(square("e")), len(new("p")), len(new("pq"))) == (16, 13, 9)
assert new("pq") <= new("p")

ALT = ("Two copies of a grid with nine columns and six rows of blocks. In the left copy a place p covers a square of four by four blocks. "
       "A new place e covers another such square, which has three blocks in common with the first one. The other 13 blocks are colored and "
       "have a dot. In the right copy there is also a place q, whose square has four more blocks in common with the square of e. "
       "Now 9 blocks are colored and have a dot.")


def draw(c, names):
    c.view(-0.15, W + 0.15, -0.15, H + 0.75)
    fresh = new(names)
    for x in range(W):
        for y in range(H):
            fill = tint("accent", 0.6) if (x, y) in fresh else tint("ink", 0.86) if (x, y) in cover(names) else "white"
            c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=fill, color="light", width=0.4)
    for x, y in fresh:
        c.circle((x + 0.5, y + 0.5), 0.09, color="accent", fill="accent")
    for n in names + "e":
        x, y = CORNER[n]
        c.polygon([(x, y), (x + 4, y), (x + 4, y + 4), (x, y + 4)], color="accent" if n == "e" else "ink", width=1.8 if n == "e" else 1.1)
    c.label((CORNER["p"][0] + 0.55, CORNER["p"][1] + 4.05), "p", pos="above", size="footnotesize")
    if "q" in names:
        c.label((CORNER["q"][0] + 3.5, CORNER["q"][1] + 4.0), "q", pos="above", size="footnotesize")
    c.label((CORNER["e"][0] + 1.5, 4.05), "e", pos="above", color="accent", size="footnotesize")


@figure("c7-subm-diminishing", size=(FULL, 1.95), panels=2, alt=ALT)
def diminishing(left, right):
    draw(left, "p")
    draw(right, "pq")
