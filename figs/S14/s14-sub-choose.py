"""S14, Chapter 7, fig:sub-choose. The four steps of substitution for 3x + y = 5, 2x - 3y = 7, in boxes joined by
arrows: y = 5 - 3x, then 2x - 3(5 - 3x) = 7, then x = 2, then y = -1."""

from mhb.figlib import FILL, FULL, figure, tint

H = 0.62
BOXES = [  # (centre x, width, lines of math)
    (0.0, 2.0, ["3x + y = 5", "2x - 3y = 7"]),
    (3.0, 1.8, ["y = 5 - 3x"]),
    (6.1, 3.0, ["2x - 3(5 - 3x) = 7"]),
    (9.2, 1.7, ["11x = 22", "x = 2"]),
    (12.1, 2.3, ["y = 5 - 3 \\times 2", "y = -1"]),
]
STEPS = ["1", "2", "3", "4"]


@figure("s14-sub-choose", size=(FULL * 0.95, 1.3), alt="Five boxes in a row, joined by arrows numbered 1 to 4 for the four steps. The first box holds the system 3x + y = 5 and 2x - 3y = 7. An arrow labelled 1 leads to y = 5 - 3x. An arrow labelled 2 leads to 2x - 3(5 - 3x) = 7. An arrow labelled 3 leads to 11x = 22 and x = 2. An arrow labelled 4 leads to y = 5 - 3 times 2 and y = -1.")
def choose(c):
    x, y = 2, 5 - 3 * 2
    assert 3 * x + y == 5 and 2 * x - 3 * y == 7 and 2 * x - 3 * (5 - 3 * x) == 7 and 11 * x == 22
    for i, (cx, w, rows) in enumerate(BOXES):
        sq = [(cx - w / 2, -H), (cx + w / 2, -H), (cx + w / 2, H), (cx - w / 2, H)]
        c.polygon(sq, fill=tint("accent", 0.6 if i == len(BOXES) - 1 else 0.9), color=None, layer=FILL)
        c.path(sq, color="ink", width=0.7, closed=True)
        n = len(rows)
        for k, r in enumerate(rows):
            c.label((cx, (n - 1) * 0.22 - k * 0.44), r, pos="center", size="small")
        if i:
            px, pw, _ = BOXES[i - 1]
            a, b = px + pw / 2 + 0.05, cx - w / 2 - 0.05
            c.path([(a, 0), (b, 0)], color="accent", width=1.0, arrow="->")
            c.text(((a + b) / 2, 0), STEPS[i - 1], pos="above", size="footnotesize", gap=3)
