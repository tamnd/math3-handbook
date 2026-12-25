"""F9, Chapter 11, fig:dsdt-map. Which regularity property is proved for which class, and from what."""

from mhb.figlib import FULL, figure, tint

COLUMNS = ["measurable", "property of Baire", "perfect set property", "determined"]
ROWS = [
    ("Borel", None, ["ZFC", "ZFC", "ZFC", "ZFC"]),
    (None, r"\mathbf{\Sigma}^1_1", ["ZFC", "ZFC", "ZFC", "MC"]),
    (None, r"\mathbf{\Pi}^1_1", ["ZFC", "ZFC", "MC", "MC"]),
    (None, r"\mathbf{\Sigma}^1_2", ["MC", "MC", "MC", "WC"]),
    ("projective", None, ["WC", "WC", "WC", "WC"]),
    (None, r"\mathbf{L}(\mathbb{R})", ["WC", "WC", "WC", "WC"]),
]
ORDER = {"ZFC": 0, "MC": 1, "WC": 2}
# A larger class or a stronger property never needs less.
for (_, _, a), (_, _, b) in zip(ROWS, ROWS[1:]):
    assert all(ORDER[p] <= ORDER[q] for p, q in zip(a, b))
FILL = {"ZFC": tint("accent", 0.92), "MC": tint("accent", 0.7), "WC": tint("accent", 0.45)}
W, H, LEFT = 2.6, 0.62, 1.9

ALT = ("A table with six rows and four columns. The columns are measurable, property of Baire, perfect set property and "
       "determined. The row Borel has ZFC four times. Sigma one 1 has ZFC three times and then MC. Pi one 1 has ZFC, "
       "ZFC, MC, MC. Sigma one 2 has MC three times and then WC. The rows projective and L of R have WC four times. The "
       "cells get darker from ZFC to MC to WC.")


@figure("f9-dsdt-map", size=(FULL * 0.98, 2.5), alt=ALT)
def table(c):
    for j, name in enumerate(COLUMNS):
        c.text((LEFT + W * (j + 0.5), 0.36), name, size="scriptsize")
    for i, (words, math, cells) in enumerate(ROWS):
        y = -H * (i + 0.5)
        if words:
            c.text((LEFT / 2 - 0.1, y), words, size="footnotesize")
        else:
            c.label((LEFT / 2 - 0.1, y), math, pos="center", size="footnotesize")
        for j, cell in enumerate(cells):
            x = LEFT + W * j
            c.polygon([(x, y - H / 2), (x + W, y - H / 2), (x + W, y + H / 2), (x, y + H / 2)], color="ink", width=0.6,
                      fill=FILL[cell])
            c.text((x + W / 2, y), cell, size="footnotesize")
