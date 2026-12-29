"""F11, Chapter 2, fig:pths-eckmann-hilton. The four steps that move alpha around beta in the second loop space.

Each panel is a square whose sides are all refl_a; a 2-loop is a box in it, and composition goes from bottom to top
(first the lower box) and, for the horizontal composites, from left to right. The program keeps each box as
(x0, x1, y0, y1) in the unit square and checks the order of the boxes: alpha below beta in the first panel, beta
below alpha in the last, and in the two middle panels the two boxes in different columns, so that they can slide
past each other. From the second panel to the third each box keeps its column and only moves up or down: this is
the interchange of the lemma.
"""

from mhb.figlib import FULL, figure

H = 1.75
S, GAP, Y0 = 0.9, 0.42, 0.55
PANELS = [
    (r"\alpha \bullet \beta", {"a": (0.08, 0.92, 0.08, 0.46), "b": (0.08, 0.92, 0.54, 0.92)}),
    (r"\alpha \star \beta", {"a": (0.08, 0.46, 0.08, 0.46), "b": (0.54, 0.92, 0.54, 0.92)}),
    (r"\alpha \star' \beta", {"a": (0.08, 0.46, 0.54, 0.92), "b": (0.54, 0.92, 0.08, 0.46)}),
    (r"\beta \bullet \alpha", {"a": (0.08, 0.92, 0.54, 0.92), "b": (0.08, 0.92, 0.08, 0.46)}),
]


def below(u, v):
    return u[3] <= v[2]


def apart(u, v):
    return u[1] <= v[0] or v[1] <= u[0]


(_, b1), (_, b2), (_, b3), (_, b4) = PANELS
assert below(b1["a"], b1["b"]) and below(b4["b"], b4["a"])
assert apart(b2["a"], b2["b"]) and below(b2["a"], b2["b"]) and b2["a"][1] <= b2["b"][0]
assert apart(b3["a"], b3["b"]) and below(b3["b"], b3["a"]) and b3["a"][1] <= b3["b"][0]
assert b2["a"][:2] == b3["a"][:2] and b2["b"][:2] == b3["b"][:2]
X = [0.2 + k * (S + GAP) for k in range(4)]
assert X[-1] + S <= FULL - 0.2
ALT = ("Four squares in a row with equals signs between them. In the first square alpha fills the lower half and "
       "beta the upper half; below it is written alpha composed with beta. In the second, alpha is a small box at "
       "the lower left and beta a small box at the upper right: alpha star beta. In the third, alpha is at the upper "
       "left and beta at the lower right: alpha star prime beta. In the fourth, beta fills the lower half and alpha "
       "the upper half: beta composed with alpha.")


@figure("f11-pths-eckmann-hilton", size=(FULL, H), alt=ALT)
def eckmann_hilton(c):
    c.view(0, FULL, 0, H)
    for k, (name, boxes) in enumerate(PANELS):
        x0 = X[k]
        c.polygon([(x0, Y0), (x0 + S, Y0), (x0 + S, Y0 + S), (x0, Y0 + S)], color="muted", width=0.5)
        for key, col, t in (("a", "series1", r"\alpha"), ("b", "series2", r"\beta")):
            u0, u1, v0, v1 = boxes[key]
            pts = [(x0 + S * u0, Y0 + S * v0), (x0 + S * u1, Y0 + S * v0), (x0 + S * u1, Y0 + S * v1),
                   (x0 + S * u0, Y0 + S * v1)]
            c.region(pts, color=col, k=0.7, edge=col, width=0.6)
            c.label((x0 + S * (u0 + u1) / 2, Y0 + S * (v0 + v1) / 2), t, pos="center", color=col,
                    size="footnotesize")
        c.label((x0 + S / 2, Y0 - 0.25), name, pos="center", size="footnotesize")
        if k < 3:
            c.label((x0 + S + GAP / 2, Y0 + S / 2), "=", pos="center")
