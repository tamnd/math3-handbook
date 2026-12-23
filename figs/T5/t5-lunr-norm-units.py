"""T5, Chapter 6, fig:lunr-norm-units. The norm of an unramified extension on the levels of the unit groups.

The program checks for q = 2 and n = 3 that the norm and the trace from F_8 to F_2 are onto. F_8 is F_2[z] with
z^3 = z + 1, and an element is a number from 0 to 7 with the bits of its coordinates.
"""

from mhb.figlib import FULL, figure, tint


def mul(a, b):
    r = 0
    for i in range(3):
        if b >> i & 1:
            r ^= a << i
    for i in (4, 3):
        if r >> i & 1:
            r ^= 0b1011 << (i - 3)
    return r


def norm(a):
    s = mul(a, a)
    return mul(a, mul(s, mul(s, s)))


def trace(a):
    s = mul(a, a)
    return a ^ s ^ mul(s, s)


assert {norm(a) for a in range(1, 8)} == {1} and {trace(a) for a in range(8)} == {0, 1}

ROWS = [("0", r"\mathbb{F}_{q^n}^\times", r"\mathbb{F}_q^\times", "norm"),
        ("1", r"\mathbb{F}_{q^n}", r"\mathbb{F}_q", "trace"),
        ("2", r"\mathbb{F}_{q^n}", r"\mathbb{F}_q", "trace"),
        ("3", r"\mathbb{F}_{q^n}", r"\mathbb{F}_q", "trace")]

ALT = ("Two columns of four boxes, for the levels 0, 1, 2, 3 of the units of L and of K. In the left column are "
       "the multiplicative group of the field with q^n elements and three times its additive group. In the right "
       "column are the same groups for the field with q elements. Arrows lead from left to right, with the word "
       "norm on the level 0 and the word trace on the others.")


@figure("t5-lunr-norm-units", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.5, 8.6, -4.35, 0.75)
    c.label((-0.75, 0.4), r"\text{level}", pos="center", size="footnotesize", color="muted", gap=0)
    c.label((1.4, 0.4), "U_L", pos="center", size="small", gap=0)
    c.label((6.9, 0.4), "U_K", pos="center", size="small", gap=0)
    for r, (level, left, right, word) in enumerate(ROWS):
        y = -r - 0.5
        k = 0.65 if r == 0 else 0.86
        for x0, name in ((0.0, left), (5.5, right)):
            c.polygon([(x0, y - 0.5), (x0 + 2.8, y - 0.5), (x0 + 2.8, y + 0.5), (x0, y + 0.5)], color="ink", width=0.7,
                      fill=tint("accent", k))
            c.label((x0 + 1.4, y), name, pos="center", size="small", gap=0)
        c.label((-0.75, y), level, pos="center", size="footnotesize", color="muted", gap=0)
        c.arrow((3.0, y - 0.12), (5.3, y - 0.12), color="accent", width=1.0)
        c.text((4.15, y + 0.17), word, size="footnotesize", gap=0)
    for x0 in (1.4, 6.9):
        c.label((x0, -4.2), r"\vdots", pos="center", size="small", gap=0)
