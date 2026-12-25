"""D14, Chapter 1, fig:tihi-lazy. The tree of the words yw below a root y, for L = 3.

The program computes, for each possible set of accepting paths, the answers of the set B from the leaves to the root, and
checks that the root says yes exactly if no path accepts.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

L = 3
WORDS = [["".join(w) for w in product("01", repeat=d)] for d in range(L + 1)]
assert [len(ws) for ws in WORDS] == [1, 2, 4, 8]
for accepting in product((False, True), repeat=2**L):   # which of the paths of N_i on y accept
    inside = {w: not a for w, a in zip(WORDS[L], accepting)}
    for d in range(L - 1, -1, -1):
        for w in WORDS[d]:
            inside[w] = inside[w + "0"] and inside[w + "1"]
    assert inside[""] == (not any(accepting))


def place(w):
    """The middle of the leaves below w, and a height for each level."""
    leaves = [i for i, v in enumerate(WORDS[L]) if v.startswith(w)]
    return sum(leaves) / len(leaves), 1.15 * (L - len(w))


ALT = ("A binary tree with the root y at the top and four levels. Below y are y0 and y1, then the four words y00 to "
       "y11, and at the bottom the eight leaves y000 to y111 in shaded boxes. At the left of the three upper levels "
       "stands: yes if both words below say yes. At the left of the leaves stands: yes if this path does not accept.")


@figure("d14-tihi-lazy", size=(FULL, 2.3), alt=ALT)
def lazy(c):
    at = {w: place(w) for ws in WORDS for w in ws}
    for w, (x, y) in at.items():
        if len(w) < L:
            for b in "01":
                c.segment((x, y), at[w + b], width=0.6)
    for w, (x, y) in at.items():
        leaf = len(w) == L
        c.rounded_rect(x - 0.42, y - 0.24, x + 0.42, y + 0.24, 0.1, width=0.6, color="accent" if leaf else "ink",
                       fill=tint("accent", 0.8) if leaf else "white")
        c.label((x, y), "y" + w, pos="center", size="footnotesize")
    top = 1.15 * L
    c.brace((-0.75, 1.15 - 0.2), (-0.75, top + 0.2), amplitude=3.5)
    c.text((-1.0, (1.15 + top) / 2 + 0.19), "yes if both", pos="left", size="footnotesize")
    c.text((-1.0, (1.15 + top) / 2 - 0.19), "words below say yes", pos="left", size="footnotesize")
    c.text((-0.6, 0.19), "yes if the path", pos="left", size="footnotesize")
    c.text((-0.6, -0.19), "does not accept", pos="left", size="footnotesize")
