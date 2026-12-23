"""G17, Chapter 5, fig:gend-corners.

Left: the square is cut by A (the right half) and B (the upper half) into four corners, and one edge of each of the six
types joins two corners. Right: the opposite corners of A and B at the upper right and at the lower left. The program
counts how often each type counts on the two sides of the inequality of the corners.
"""

from mhb.figlib import FULL, figure, tint

POINTS = {1: ((-1.45, 1.05), (1.45, 1.05)), 2: ((1.25, 1.35), (1.25, -1.35)), 3: ((-1.45, -1.05), (1.45, -1.05)),
          4: ((-1.25, 1.35), (-1.25, -1.35)), 5: ((0.75, 0.5), (-0.75, -0.5)), 6: ((-0.75, 0.5), (0.75, -0.5))}
A, B = (lambda p: p[0] > 0), (lambda p: p[1] > 0)


def counts(p, q):
    left = (A(p) and B(p)) != (A(q) and B(q)), (A(p) or B(p)) != (A(q) or B(q))
    return sum(left), (A(p) != A(q)) + (B(p) != B(q))


assert {k: counts(*e) for k, e in POINTS.items()} == {1: (1, 1), 2: (1, 1), 3: (1, 1), 4: (1, 1), 5: (2, 2), 6: (0, 2)}
S = 2.0
NAMES = [((1.95, 1.95), r"A \cap B", "below left"), ((-1.95, 1.95), r"A^* \cap B", "below right"),
         ((1.95, -1.95), r"A \cap B^*", "above left"), ((-1.95, -1.95), r"A^* \cap B^*", "above right")]
ALT = ("Two squares, each divided into four corners by a vertical and a horizontal line. In the left square the edges 1 to "
       "4 join neighbouring corners, and the edges 5 and 6 join opposite corners. In the right square the corner at the "
       "upper right and the corner at the lower left are coloured, and each has its own closed border.")


@figure("g17-gend-corners", size=(FULL, 2.45), panels=2, share=True, alt=ALT)
def corners(a, b):
    for canvas in (a, b):
        canvas.view(-2.5, 2.5, -2.15, 2.45)
        canvas.path([(-S, -S), (S, -S), (S, S), (-S, S)], color="muted", width=0.7, closed=True)
        main = canvas is a
        canvas.path([(0, -S), (0, S)], color="ink", width=1.1, dash="solid" if main else "dashed")
        canvas.path([(-S, 0), (S, 0)], color="ink", width=1.1, dash="solid" if main else "dashed")
        for p, name, pos in (((-1, S), "A^*", "above"), ((1, S), "A", "above"), ((S, 1), "B", "right"),
                             ((S, -1), "B^*", "right")):
            canvas.label(p, name, pos=pos, gap=3)
    for k, (p, q) in POINTS.items():
        heavy = k == 6
        a.path([p, q], color="accent", width=1.6 if heavy else 0.9)
        for e in (p, q):
            a.point(e, color="accent", r=1.7)
    for p, k, pos in (((0.32, 1.05), 1, "above"), ((1.25, 0.3), 2, "right"), ((0.32, -1.05), 3, "below"),
                      ((-1.25, 0.3), 4, "left"), ((0.42, 0.28), 5, "below right"), ((-0.42, 0.28), 6, "below left")):
        a.label(p, str(k), pos=pos, size="footnotesize", gap=2.5)
    for s in (1, -1):
        x0, x1 = sorted((s * 0.14, s * 1.86))
        b.rounded_rect(x0, x0, x1, x1, 0.25, color="accent", width=1.4, fill=tint("accent", 0.82))
    b.label((1, 1), NAMES[0][1], pos="center")
    b.label((-1, 1), NAMES[1][1], pos="center", color="muted")
    b.label((1, -1), NAMES[2][1], pos="center", color="muted")
    b.label((-1, -1), NAMES[3][1], pos="center")
