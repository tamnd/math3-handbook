"""D14, Chapter 8, fig:bqpc-simon-lines. The plane of the results of Simon's algorithm in the cube, for s = 110.

The program finds the words y with s . y = 0 and the pairs x, x + s.
"""

from itertools import product

from mhb.figlib import figure, tint

S = (1, 1, 0)
WORDS = list(product((0, 1), repeat=3))
PLANE = [y for y in WORDS if sum(a * b for a, b in zip(S, y)) % 2 == 0]
PAIRS = {frozenset((x, tuple(a ^ b for a, b in zip(x, S)))) for x in WORDS}
assert PLANE == [(0, 0, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1)] and len(PAIRS) == 4

ALT = ("A cube with thin grey edges, and at each corner the word of three bits. The first bit grows to the right, the second to the back and the "
       "third upwards. A grey rectangle cuts the cube along the diagonals of the lower and the upper face. Its corners 000, 110, 111 and 001 are large coloured dots, and "
       "the other four corners are small black dots. Dashed coloured lines join 000 with 110 and 100 with 010 in the lower face, "
       "and 001 with 111 and 101 with 011 in the upper face.")


def at(w):
    return (2.6 * w[0] + 1.15 * w[1], 0.85 * w[1] + 2.3 * w[2])


@figure("d14-bqpc-simon-lines", size=(3.2, 2.55), alt=ALT)
def draw(c):
    c.polygon([at(w) for w in ((0, 0, 0), (1, 1, 0), (1, 1, 1), (0, 0, 1))], color=None, fill=tint("ink", 0.85))
    for u, v in product(WORDS, repeat=2):
        if u < v and sum(a != b for a, b in zip(u, v)) == 1:
            c.segment(at(u), at(v), color="muted", width=0.6)
    for pair in PAIRS:
        u, v = sorted(pair)
        c.segment(at(u), at(v), color="accent", width=1.2, dash="dashed")
    for w in WORDS:
        on = w in PLANE
        c.point(at(w), r=2.8 if on else 1.7, color="accent" if on else "ink")
        c.label(at(w), "".join(map(str, w)), pos="left" if w[0] == 0 else "right", size="footnotesize", gap=5)
    c.view(-0.8, 4.6, -0.25, 3.4)
