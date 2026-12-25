"""D14, Chapter 2, fig:npcr-zigzag. Three chains of the proof of Berman and Hartmanis.

A chain is a list of lengths of words, first on one side, then on the other. The program computes the pairs of h with
the rule of the proof, and it checks that h pairs each drawn word on the left with one on the right.
"""

from mhb.figlib import FULL, figure

# (side of the first word, lengths, horizontal shift): the sides alternate along a chain
CHAINS = [("left", [1, 2.4, 3.5, 4.9, 6.2, 7.4], 0), ("right", [0.6, 1.9, 3.2, 4.4, 6.0, 7.2], 1),
          ("right", [2.6, 4.0, 5.3, 6.9], 2)]
X = {"left": 0.0, "right": 6.0}
GAP = 0.55
OTHER = {"left": "right", "right": "left"}


def vertices(chain):
    side, lengths, shift = chain
    out = []
    for v in lengths:
        out.append((side, v, shift))
        side = OTHER[side]
    return out


def taken(chain):
    """The arrows that h takes: those of f if the chain starts on the left, and those of g if on the right."""
    vs = vertices(chain)
    return [(a, b) for a, b in zip(vs, vs[1:]) if a[0] == chain[0]]


for ch in CHAINS:
    assert all(a < b for a, b in zip(ch[1], ch[1][1:]))                    # f and g make words longer
    ends = [v for arrow in taken(ch) for v in arrow]
    assert len(ends) == len(set(ends)) == len(vertices(ch))                # each word is in one pair

ALT = ("Two columns of dots, the left copy and the right copy of the words, with the length of a word "
       "as height. Three zigzag chains of arrows go to and fro between the columns, and each arrow goes up. The "
       "arrows from left to right are solid and are f, those from right to left are dashed and are g. The first "
       "chain starts with a ring on the left, and its solid arrows are thick. The other two start with a ring on the "
       "right, and their dashed arrows are thick.")


@figure("d14-npcr-zigzag", size=(FULL, 3.1), aspect="auto", alt=ALT)
def zigzag(c):
    def at(v):
        side, height, k = v
        return (X[side] + (k - 1) * GAP, height)
    c.arrow((-1.6, 0), (-1.6, 8), color="ink", width=0.5)
    c.text((-1.6, 4), "length", pos="left", size="footnotesize")
    for ch in CHAINS:
        vs, bold = vertices(ch), taken(ch)
        for a, b in zip(vs, vs[1:]):
            p, q = at(a), at(b)
            u = (p[0] + 0.03 * (q[0] - p[0]), p[1] + 0.03 * (q[1] - p[1]))
            v = (p[0] + 0.97 * (q[0] - p[0]), p[1] + 0.97 * (q[1] - p[1]))
            thick = (a, b) in bold
            c.arrow(u, v, color="accent" if thick else "muted", width=1.6 if thick else 0.6,
                    dash="solid" if a[0] == "left" else "dashed")
        for i, v in enumerate(vs):
            c.point(at(v), color="ink", hollow=i == 0, r=2.2 if i == 0 else 1.6)
    c.text((X["left"], 8.3), "left copy", pos="above", size="footnotesize")
    c.text((X["right"], 8.3), "right copy", pos="above", size="footnotesize")
