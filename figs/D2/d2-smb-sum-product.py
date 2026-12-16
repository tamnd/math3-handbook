"""D2, Chapter 7, fig:smb-sum-product. A product of two classes as a grid of pairs.

The class A has one object of size 1 and two of size 2 (two boxes side by side, and two boxes stacked); the class B has
one object of size 1 and one of size 3. Each object is drawn as its atoms, unit boxes, in the colour of its class. The
method: the program forms all pairs, writes the size of each pair in its cell, checks that the sizes give the
coefficients of A(x) B(x) = (x + 2x^2)(x + x^3) = x^2 + 2x^3 + x^4 + 2x^5, and boxes the one pair of size 4.
"""

from mhb.figlib import FULL, figure, style

A = [("a1", 1, "row"), ("a2", 2, "row"), ("a3", 2, "col")]
B = [("b1", 1, "row"), ("b2", 3, "row")]
sizes = {}
for _, s, _ in A:
    for _, t, _ in B:
        sizes[s + t] = sizes.get(s + t, 0) + 1
assert sizes == {2: 1, 3: 2, 4: 1, 5: 2}

ALT = ("Left, the class A: one box in blue, two blue boxes side by side, and two blue boxes stacked. Top, the class "
       "B: one orange box and three orange boxes in a row. The grid has a cell for each pair, with the A object then "
       "the B object and the size of the pair: 2, 4 in the first row, 3, 5 in the second and 3, 5 in the third. The "
       "cell of size 4 is framed.")

U = 0.26


def draw(c, x, y, n, shape, col):
    """Draw n unit boxes from (x, y) as the left middle, in a row or stacked; return the right end."""
    for i in range(n):
        if shape == "row":
            x0, y0 = x + i * U, y - U / 2
        else:
            x0, y0 = x, y - U + i * U - (n - 2) * U / 2
        c.polygon([(x0, y0), (x0 + U, y0), (x0 + U, y0 + U), (x0, y0 + U)], color=col, width=style.VECTOR,
                  fill=f"{col}!20")
    return x + (n * U if shape == "row" else U)


@figure("d2-smb-sum-product", size=(FULL * 0.9, 2.0), alt=ALT)
def sum_product(c):
    ca, cb = "series1", "series2"
    W, H = 1.9, 0.75
    c.label((-1.2, 0.55), r"\mathcal{A}", pos="center", color=ca, size="small")
    c.label((-0.45, 1.15), r"\mathcal{B}", pos="center", color=cb, size="small")
    for j, (_, t, sh) in enumerate(B):
        draw(c, j * W + 0.2, 0.75, t, sh, cb)
    c.segment((-1.6, 0.4), (2 * W, 0.4), color="muted", width=style.CTRL)
    c.segment((-0.1, 1.5), (-0.1, -len(A) * H + 0.2), color="muted", width=style.CTRL)
    for i, (_, s, sh) in enumerate(A):
        y = -i * H
        draw(c, -1.3 if s == 1 else -1.42, y, s, sh, ca)
        for j, (_, t, tsh) in enumerate(B):
            x = j * W + 0.1
            e = draw(c, x, y, s, sh, ca)
            e = draw(c, e + 0.06, y, t, tsh, cb)
            c.label((x + 1.5, y), str(s + t), pos="center", size="scriptsize", color="muted")
            if s + t == 4:
                c.rounded_rect(x - 0.08, y - 0.3, x + 1.72, y + 0.3, 0.06, color="ink", width=style.VECTOR)
