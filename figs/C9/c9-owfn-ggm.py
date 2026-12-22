"""C9, Chapter 2, fig:owfn-ggm. The tree of a function on three bits and the path of the input 101.

The toy generator sends a byte to the first two bytes of its SHA-256 value, as the function Small of
examples/C9/prng. The program computes the 15 labels from the key 2a and asserts the leaves bc ee 9e 8e 3f 39 68 32
and the value 39 at 101.
"""

from hashlib import sha256

from mhb.figlib import figure, style, tint

LEVELS = [[0x2A]]
for _ in range(3):
    LEVELS.append([b for s in LEVELS[-1] for b in sha256(bytes([s])).digest()[:2]])
assert LEVELS[1] == [0x68, 0x48] and LEVELS[2] == [0xAA, 0xA9, 0x44, 0xBD]
assert LEVELS[3] == [0xBC, 0xEE, 0x9E, 0x8E, 0x3F, 0x39, 0x68, 0x32]
X = (1, 0, 1)
PATH = [0]
for b in X:
    PATH.append(2 * PATH[-1] + b)
assert PATH == [0, 1, 2, 5] and LEVELS[3][5] == 0x39

ALT = ("A binary tree with the key 2a at the root. The labels are 68 and 48 on level one, aa, a9, 44 and bd on level "
       "two, and bc, ee, 9e, 8e, 3f, 39, 68 and 32 at the leaves, under which stand the inputs 000 to 111. The thick "
       "path of the input 101 goes right, left, right through 48 and 44 to the leaf 39.")


@figure("c9-owfn-ggm", size=(4.8, 2.4), aspect="auto", alt=ALT)
def tree(c):
    c.view(-0.9, 14.9, -1.2, 6.8)

    def at(d, i):
        return (2 * (i + 0.5) * 2 ** (3 - d) - 1, 6 - 2 * d)

    for d in range(3):
        for i in range(2 ** d):
            for b in (0, 1):
                on = PATH[d] == i and PATH[d + 1] == 2 * i + b
                p, q = at(d, i), at(d + 1, 2 * i + b)
                c.segment(p, q, color="accent" if on else "muted", width=1.8 if on else style.AXIS)
                if d < 2 or on:
                    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 0.1), str(b), size="footnotesize", gap=3,
                            pos="above left" if b == 0 else "above right", color="accent" if on else "muted")
    for d in range(4):
        for i, s in enumerate(LEVELS[d]):
            x, y = at(d, i)
            on = PATH[d] == i
            c.rounded_rect(x - 0.52, y - 0.42, x + 0.52, y + 0.42, 0.15, color="accent" if on else "ink",
                           fill=tint("accent", 0.7) if on else "white")
            c.label((x, y), rf"\mathtt{{{s:02x}}}", pos="center", size="footnotesize")
    for i in range(8):
        c.label((at(3, i)[0], -0.45), f"{i:03b}", pos="below", size="footnotesize")
