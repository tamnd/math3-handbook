"""F1, Chapter 3, fig:pf-proof-shapes. Four shapes of a proof of "if P, then Q" as flow diagrams.

Direct: from P by steps to Q. Contrapositive: from not Q by steps to not P. Contradiction: from P and not Q by steps
to a false statement. Cases: P splits into case 1 and case 2, and each case leads to Q. The program checks that the
four shapes have the boxes listed in the alt text.
"""

from mhb.figlib import FULL, figure, tint

SHAPES = {
    "direct": [r"P", r"\cdots", r"Q"],
    "contrapositive": [r"\neg Q", r"\cdots", r"\neg P"],
    "contradiction": [r"P \wedge \neg Q", r"\cdots", r"\text{false}"],
}
assert all(len(v) == 3 for v in SHAPES.values())

ALT = ("Four small diagrams side by side, each read from top to bottom. (a) Direct: a box P, an arrow to dots, an "
       "arrow to a box Q. (b) Contrapositive: a box not Q, an arrow to dots, an arrow to a box not P. (c) "
       "Contradiction: a box P and not Q, an arrow to dots, an arrow to a box false. (d) Cases: a box P with two "
       "arrows, to case 1 and to case 2, and an arrow from each case to one box Q.")

W, H = 0.8, 0.34


def box(c, x, y, s, goal=False, w=W):
    c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.07, color="accent" if goal else "ink",
                   width=1.0 if goal else 0.6, fill=tint("accent", 0.85) if goal else "white")
    c.label((x, y), s, pos="center", size="footnotesize")


def chain(c, items):
    ys = [0, -0.6, -1.2]
    w = 1.1 if len(items[0]) > 6 else W
    box(c, 0, ys[0], items[0], w=w)
    c.label((0, ys[1]), items[1], pos="center")
    box(c, 0, ys[2], items[2], goal=True, w=w)
    c.arrow((0, ys[0] - H / 2 - 0.02), (0, ys[1] + 0.12))
    c.arrow((0, ys[1] - 0.12), (0, ys[2] + H / 2 + 0.02))


@figure("f1-proof-shapes", size=(FULL, 1.75), panels=4, alt=ALT)
def shapes(a, b, c, d):
    for p, (name, items) in zip((a, b, c), SHAPES.items()):
        chain(p, items)
        p.caption = name
    box(d, 0, 0, "P")
    box(d, -0.55, -0.6, r"\text{case 1}", w=0.75)
    box(d, 0.55, -0.6, r"\text{case 2}", w=0.75)
    box(d, 0, -1.2, "Q", goal=True)
    d.arrow((-0.1, -H / 2 - 0.02), (-0.45, -0.6 + H / 2 + 0.02))
    d.arrow((0.1, -H / 2 - 0.02), (0.45, -0.6 + H / 2 + 0.02))
    d.arrow((-0.45, -0.6 - H / 2 - 0.02), (-0.1, -1.2 + H / 2 + 0.02))
    d.arrow((0.45, -0.6 - H / 2 - 0.02), (0.1, -1.2 + H / 2 + 0.02))
    d.caption = "cases"
