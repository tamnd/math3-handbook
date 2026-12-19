"""D11, Chapter 11, fig:cons-gray. The reflected Gray code: the construction and the cycle on the cube.

Left: the codes of lengths 1, 2 and 3. Each code is the one before it, followed by the same list read upwards with a
1 in front; the dashed line marks the mirror. Right: the cube whose corners are the eight words of 3 bits, two
corners joined when they differ in one bit. The code of length 3 is a cycle through all corners (heavy edges). The
method: the program builds the codes as examples/D11/debruijn does, checks that cyclic neighbours differ in one bit,
and checks that the heavy edges are edges of the cube.
"""

from mhb.figlib import FULL, figure


def gray(d):
    code = [0]
    for i in range(d):
        code += [w | (1 << i) for w in reversed(code)]
    return code


def word(w, d):
    return format(w, f"0{d}b") if d else ""


CODES = [gray(d) for d in (1, 2, 3)]
for d, c in zip((1, 2, 3), CODES):
    assert sorted(c) == list(range(2 ** d))
    assert all(bin(c[i] ^ c[(i + 1) % len(c)]).count("1") == 1 for i in range(len(c)))
assert [word(w, 3) for w in CODES[2]] == ["000", "001", "011", "010", "110", "111", "101", "100"]


def pos(w):
    a, b, c = (w >> 2) & 1, (w >> 1) & 1, w & 1
    return (c * 1.5 + a * 0.75, b * 1.5 + a * 0.6)


CUBE = [(u, v) for u in range(8) for v in range(u + 1, 8) if bin(u ^ v).count("1") == 1]
assert len(CUBE) == 12
CYCLE = [(CODES[2][i], CODES[2][(i + 1) % 8]) for i in range(8)]
assert all(tuple(sorted(e)) in CUBE for e in CYCLE)

ALT = ("Left: three columns of binary words. The first is 0, 1. The second is 00, 01, 11, 10. The third is 000, 001, "
       "011, 010, 110, 111, 101, 100. A dashed line cuts each column in half. Right: a cube drawn in perspective with "
       "a word of three bits at each corner; eight of its twelve edges are heavy and form a closed path through all "
       "corners.")


@figure("d11-cons-gray", size=(FULL, 2.2), panels=2, alt=ALT, ratios=(1.0, 1.0))
def gray_fig(left, right):
    dy = 0.36
    for k, (d, c) in enumerate(zip((1, 2, 3), CODES)):
        x = k * 1.25
        n = len(c)
        top = 3.9
        for i, w in enumerate(c):
            left.label((x, top - i * dy), rf"\mathtt{{{word(w, d)}}}", pos="center", size="footnotesize")
        ym = top - (n / 2 - 0.5) * dy
        left.segment((x - 0.4, ym), (x + 0.4, ym), color="muted", width=0.5, dash="dashed")
        left.label((x, top + 0.42), rf"G_{d}", pos="center", size="footnotesize")
    for u, v in CUBE:
        right.segment(pos(u), pos(v), color="light", width=0.6)
    for u, v in CYCLE:
        right.segment(pos(u), pos(v), color="ink", width=1.4)
    for w in range(8):
        right.point(pos(w), r=1.8)
        right.label(pos(w), rf"\mathtt{{{word(w, 3)}}}", pos={6: "above", 4: "above left"}.get(w, "below right" if w & 1 else "below left"),
                    size="scriptsize")
