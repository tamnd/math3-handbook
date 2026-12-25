"""G13, Chapter 5, fig:mph-table. The implications between the properties, with an example against each converse.

The program checks that the example of an arrow has all properties that follow from its second property, and that it does not
have the first one.
"""

from mhb.figlib import FULL, figure, tint

NODES = {"closed": ("closed immersion", (0, 4)), "finite": ("finite", (0, 3)), "integral": ("integral", (-2.3, 2)),
         "qfinite": ("quasi-finite", (2.3, 2)), "affine": ("affine", (-2.3, 1)), "ftype": ("finite type", (2.3, 1)),
         "qcompact": ("quasi-compact", (0, 0))}
TWO, ALG, PUNCT, LINE, PLANE = (r"\mathrm{pt} \sqcup \mathrm{pt} \to \mathrm{pt}",
                                r"\operatorname{Spec}\overline{\mathbb{Q}} \to \operatorname{Spec}\mathbb{Q}",
                                r"D(t) \to \mathbb{A}^1", r"\mathbb{A}^1 \to \mathrm{pt}",
                                r"\mathbb{A}^2 \setminus 0 \to \mathbb{A}^2")
HAS = {TWO: {"finite", "integral", "qfinite", "affine", "ftype", "qcompact"}, ALG: {"integral", "affine", "qcompact"},
       PUNCT: {"qfinite", "affine", "ftype", "qcompact"}, LINE: {"affine", "ftype", "qcompact"}, PLANE: {"qfinite", "ftype", "qcompact"}}
ARROWS = [("closed", "finite", TWO, "right"), ("finite", "integral", ALG, "above left"), ("finite", "qfinite", PUNCT, "above right"),
          ("integral", "affine", LINE, "left"), ("qfinite", "ftype", LINE, "right"), ("affine", "qcompact", PLANE, "below left"),
          ("ftype", "qcompact", ALG, "below right")]
for a, b, example, _ in ARROWS:
    assert b in HAS[example] and a not in HAS[example]
    assert all(q in have for have in HAS.values() if a in have for q in (b,))
U, H = 0.95, 0.24                                    # the height of a row and half the height of a box
HALFW = {"closed": 1.2, "finite": 0.6, "integral": 0.75, "qfinite": 0.95, "affine": 0.65, "ftype": 0.9, "qcompact": 1.1}

ALT = ("A graph of properties. Closed immersion implies finite. From finite one arrow goes left to integral and one goes right to "
       "quasi-finite. Integral implies affine, and quasi-finite implies finite type. Affine and finite type both imply "
       "quasi-compact at the bottom. Each arrow carries a morphism against the converse: two points over a point, the algebraic "
       "numbers over Q, the punctured line in the line, the line over a point, and the punctured plane in the plane.")


@figure("g13-mph-table", size=(FULL, 3.0), alt=ALT)
def table(c):
    at = {k: (x, U * y) for k, (_, (x, y)) in NODES.items()}
    for k, (name, _) in NODES.items():
        (x, y), w = at[k], HALFW[k]
        c.path([(x - w, y - H), (x + w, y - H), (x + w, y + H), (x - w, y + H)], color="muted", width=0.7, closed=True,
               fill=tint("accent", 0.88), layer=0)
        c.label((x, y), rf"\text{{{name}}}", pos="center", size="footnotesize")
    for a, b, example, side in ARROWS:
        (x0, y0), (x1, y1) = at[a], at[b]
        if x0 != x1:                                 # a slanted arrow starts at the lower corner and ends above the box
            s = 1 if x1 > x0 else -1
            p, q = ((x0 + 0.7 * s * HALFW[a], y0 - H - 0.03), (x1 - 0.4 * s * HALFW[b], y1 + H + 0.05))
        else:
            p, q = (x0, y0 - H - 0.03), (x1, y1 + H + 0.05)
        c.arrow(p, q, width=0.8)
        r = 0.32 if side.startswith("below") else 0.5
        c.label((p[0] + r * (q[0] - p[0]), p[1] + r * (q[1] - p[1])), example, pos=side, size="footnotesize", gap=3 if x0 != x1 else 5)
