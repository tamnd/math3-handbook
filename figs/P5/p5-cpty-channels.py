"""P5, Chapter 7, fig:cpty-channels. The arrows of three channels with the inputs 0 and 1.

Each arrow is a positive entry of the matrix of the channel. The program holds the matrices for one numerical value of
the noise and draws an arrow for each positive entry. It checks that the rows have the sum 1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

E = Fraction(1, 10)
# for each channel: outputs with their heights, and the entries as (input, output, value, label, place on the arrow)
SYMMETRIC = ({"0": 1, "1": 0}, [("0", "0", 1 - E, "1 - \\varepsilon"), ("0", "1", E, "\\varepsilon"),
                                ("1", "0", E, "\\varepsilon"), ("1", "1", 1 - E, "1 - \\varepsilon")])
ERASURE = ({"0": 1, "?": 0.5, "1": 0}, [("0", "0", 1 - E, "1 - \\alpha"), ("0", "?", E, "\\alpha"),
                                        ("1", "?", E, "\\alpha"), ("1", "1", 1 - E, "1 - \\alpha")])
ZEE = ({"0": 1, "1": 0}, [("0", "0", Fraction(1), "1"), ("1", "0", E, "\\alpha"), ("1", "1", 1 - E, "1 - \\alpha")])
for outputs, entries in (SYMMETRIC, ERASURE, ZEE):
    for x in "01":
        assert sum(v for a, _, v, _ in entries if a == x) == 1
    assert {b for _, b, _, _ in entries} == set(outputs)

ALT = ("Three diagrams with the inputs 0 and 1 on the left. Left: arrows from 0 to 0 and from 1 to 1 with the chance "
       "1 minus epsilon, and two crossing arrows with the chance epsilon. Middle: the arrows from 0 to 0 and from 1 "
       "to 1 have the chance 1 minus alpha, and two arrows with the chance alpha go to a question mark. Right: an "
       "arrow from 0 to 0 with the chance 1, from 1 to 0 with alpha and from 1 to 1 with 1 minus alpha.")


@figure("p5-cpty-channels", size=(FULL, 1.75), panels=3, alt=ALT)
def channels(a, b, z):
    wide, high = 2.4, 1.7
    for c, (outputs, entries) in ((a, SYMMETRIC), (b, ERASURE), (z, ZEE)):
        for x in "01":
            c.point((0, high * (x == "0")), color="accent", r=2)
            c.label((0, high * (x == "0")), x, pos="left", gap=5)
        for y, height in outputs.items():
            c.point((wide, high * height), color="ink", r=2)
            c.label((wide, high * height), "?" if y == "?" else y, pos="right", gap=5)
        for x, y, _, name in entries:
            p, q = (0.0, high * (x == "0")), (wide, high * outputs[y])
            dx, dy = q[0] - p[0], q[1] - p[1]
            tip = (p[0] + 0.95 * dx, p[1] + 0.95 * dy)
            straight = dy == 0
            c.arrow((p[0] + 0.05 * dx, p[1] + 0.05 * dy), tip, color="accent" if straight else "ink",
                    width=1.2 if straight else 0.7)
            if straight:
                c.label((wide / 2, p[1]), name, pos="above" if p[1] > 0 else "below", size="footnotesize", gap=3)
            else:
                t = 0.24 if c is a else 0.45
                side = "above right" if (dy < 0) else "below right"
                c.label((p[0] + t * dx, p[1] + t * dy), name, pos=side, size="footnotesize", gap=2)
    a.caption = "symmetric"
    b.caption = "erasure"
    z.caption = "Z-channel"
