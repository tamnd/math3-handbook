"""A15, Chapter 6, fig:frbg-near-field. The products a o b in the near-field with nine elements."""

from mhb.figlib import WIDE, figure, tint

E = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 1), (2, 2)]


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3


SQUARES = {mul(x, x) for x in E}
assert SQUARES == set(E[:4])


def near(a, b):
    return mul(a, b) if b in SQUARES else mul(mul(a, mul(a, a)), b)


assert all(near(near(a, b), c) == near(a, near(b, c)) for a in E for b in E for c in E)
SHADED = {(a, b) for a in E for b in E if near(a, b) != mul(a, b)}
assert SHADED == {(a, b) for a in E[2:] for b in E[4:]} and len(SHADED) == 24
ALT = ("A table with eight rows and eight columns. The rows and the columns are named 1, -1, i, -i, 1+i, 1-i, -1+i, -1-i. The cells contain the products. "
       "The last six rows of the last four columns are shaded.")


def name(x):
    s, t = ({0: 0, 1: 1, 2: -1}[v] for v in x)
    i = {0: "", 1: "i", -1: "-i"}[t]
    return i or str(s) if not (s and t) else str(s) + ("+" if t > 0 else "") + i


@figure("a15-frbg-near-field", size=(WIDE, 2.9), alt=ALT)
def table(c):
    w, h = 1.0, 0.58
    for r, a in enumerate(E):
        c.label((-0.5 * w, -(r + 0.5) * h), name(a), pos="center", size="small", color="accent")
        c.label(((r + 0.5) * w, 0.5 * h), name(a), pos="center", size="small", color="accent")
        for k, b in enumerate(E):
            x, y = k * w, -r * h
            c.path([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], closed=True, color="muted", width=0.4,
                   fill=tint("accent", 0.8) if (a, b) in SHADED else "white")
            c.label((x + w / 2, y - h / 2), name(near(a, b)), pos="center", size="small")
    c.label((-0.5 * w, 0.5 * h), r"a \circ b", pos="center", size="small")
    c.segment((-w, 0), (8 * w, 0), color="ink", width=1.0)
    c.segment((0, h), (0, -8 * h), color="ink", width=1.0)
    c.segment((4 * w, h), (4 * w, -8 * h), color="ink", width=0.8)
