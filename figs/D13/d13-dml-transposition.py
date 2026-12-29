"""D13, Chapter 4, fig:dml-transposition. The transposition of ex:dml-f2-cubed in the subspaces of F_2^3: the plane
a spanned by 100 and 010, the line b spanned by 001. Checked over F_2: the lower interval [a ^ b, a] and the upper
interval [b, a v b] have five elements each, x -> x + b and y -> y ^ a are inverse bijections between them, and the
lines of a go to the planes listed in the example."""

from itertools import product

from mhb.figlib import figure

VECS = list(product((0, 1), repeat=3))


def add(u, v):
    return tuple((p + q) % 2 for p, q in zip(u, v))


def span(*gens):
    s = {(0, 0, 0)}
    for g in gens:
        s |= {add(u, g) for u in s}
    return frozenset(s)


SUBSPACES = {span(*g) for k in range(4) for g in product(VECS, repeat=k)}
assert len(SUBSPACES) == 16


def plus(u, v):
    return span(*u, *v)


A, B = span((1, 0, 0), (0, 1, 0)), span((0, 0, 1))
LOW = sorted((s for s in SUBSPACES if (A & B) <= s <= A), key=len)
HIGH = sorted((s for s in SUBSPACES if B <= s <= plus(A, B)), key=len)
assert len(LOW) == len(HIGH) == 5
assert all(plus(x, B) in HIGH and plus(x, B) & A == x for x in LOW)
assert {plus(x, B) for x in LOW} == set(HIGH)

LINES = [span((1, 0, 0)), span((0, 1, 0)), span((1, 1, 0))]
PLANES = [plus(l, B) for l in LINES]
assert PLANES == [span((1, 0, 0), (0, 0, 1)), span((0, 1, 0), (0, 0, 1)), span((1, 1, 0), (0, 0, 1))]


def name(v):
    return "".join(map(str, v))


LOW_AT = {LOW[0]: (0, 0), LINES[0]: (-1, 1), LINES[1]: (0, 1), LINES[2]: (1, 1), A: (0, 2)}
HIGH_AT = {B: (4.6, 1), PLANES[0]: (3.6, 2), PLANES[1]: (4.6, 2), PLANES[2]: (5.6, 2), plus(A, B): (4.6, 3)}
LOW_LAB = {LOW[0]: r"\{000\}", A: "a", **{l: rf"\langle {name(min(l - {(0, 0, 0)}))} \rangle" for l in LINES}}
HIGH_LAB = {B: "b", plus(A, B): r"\mathbb{F}_2^3",
            **{p: rf"\langle {name(min(l - {(0, 0, 0)}))}, 001 \rangle" for l, p in zip(LINES, PLANES)}}

ALT = ("Two diamonds of five dots. The lower diamond on the left has the bottom {000}, the three lines spanned by 100, "
       "010 and 110 in the middle, and the plane a on top. The upper diamond on the right, one row higher, has the "
       "line b at the bottom, the three planes that contain 001 in the middle, and the whole space on top. An arrow "
       "from the lower to the upper diamond is labelled x maps to x join b, and a dashed arrow back is labelled y "
       "maps to y meet a. Each element goes to the element in the same place of the other diamond.")


def diamond(c, at, lab, below):
    pts = sorted(at.values(), key=lambda p: (p[1], p[0]))
    bot, mids, top = pts[0], pts[1:4], pts[4]
    for m in mids:
        c.segment(bot, m, width=0.6)
        c.segment(m, top, width=0.6)
    for s, p in at.items():
        pos = "below" if p == bot else "above" if p == top else below
        c.point(p, label=lab[s], pos=pos, r=2.0, color="accent", lcolor="ink", size="scriptsize")


@figure("d13-dml-transposition", size=(4.6, 2.3), aspect="equal", alt=ALT)
def draw(c):
    diamond(c, LOW_AT, LOW_LAB, "left")
    diamond(c, HIGH_AT, HIGH_LAB, "right")
    c.arrow((1.45, 1.75), (2.75, 2.05), color="accent", width=0.8)
    c.label((2.1, 1.98), r"x \mapsto x \vee b", pos="above", size="footnotesize")
    c.arrow((2.75, 1.65), (1.45, 1.35), color="muted", width=0.6, dash="dashed")
    c.label((2.1, 1.42), r"y \mapsto y \wedge a", pos="below", size="footnotesize")
