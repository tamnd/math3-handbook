"""N9, Chapter 1, fig:pcl-map. The equations of Section 1.2 by order and type.

The type of each equation of order 2 with real coefficients comes from the signs of the eigenvalues of its symbol, in
two space variables and the time: the program computes it from the diagonal entries and puts the box in its column.
"""

from mhb.figlib import FULL, figure, tint


def kind(diag):
    pos, neg, n = sum(d > 0 for d in diag), sum(d < 0 for d in diag), len(diag)
    zero = n - pos - neg
    if n in (pos, neg):
        return "elliptic"
    if zero == 0 and 1 in (pos, neg):
        return "hyperbolic"
    if zero == 1 and n - 1 in (pos, neg):
        return "parabolic"
    return "none"


COLUMN = {"elliptic": 0, "parabolic": 1, "hyperbolic": 2}
SECOND = [("Laplace", r"\Delta u = 0", (1, 1)), ("heat", r"u_t = k \Delta u", (1, 1, 0)),
          ("wave", r"u_{tt} = c^2 \Delta u", (1, 1, -1))]
assert [kind(d) for _, _, d in SECOND] == ["elliptic", "parabolic", "hyperbolic"]

ALT = ("A table with rows for the orders 1, 2 and 4 and four columns. In row 2 Laplace is in the column elliptic, heat in "
       "the column parabolic, wave in the column hyperbolic and Schroedinger in the column other. Transport and "
       "Burgers in row 1 and the plate equation in row 4 are also in the column other.")

W, HGT, GAP = 2.75, 1.0, 0.18
STEP = HGT + GAP


@figure("n9-pcl-map", size=(FULL * 0.95, 2.1), aspect="equal", alt=ALT)
def plan(c):
    c.view(-1.45, 4 * W + 3 * GAP + 0.05, -0.05, 4 * STEP + 0.45)

    def box(col, row, name, formula, accent=False):
        x0, y0 = col * (W + GAP), (3 - row) * STEP
        c.rounded_rect(x0, y0, x0 + W, y0 + HGT, 0.1, color="ink", width=0.5,
                       fill=tint("accent", 0.85) if accent else None)
        c.text((x0 + W / 2, y0 + 0.71), name, size="footnotesize")
        c.label((x0 + W / 2, y0 + 0.29), formula, pos="center", size="footnotesize")

    for col, name in enumerate(("elliptic", "parabolic", "hyperbolic", "other")):
        c.text((col * (W + GAP) + W / 2, 4 * STEP + 0.12), name, size="footnotesize", color="muted")
    for y, m in ((3 * STEP - GAP / 2, 1), (STEP + HGT / 2, 2), (HGT / 2, 4)):
        c.text((-0.75, y), f"order {m}", size="footnotesize", color="muted")
    box(3, 0, "transport", r"u_t + b \cdot \nabla u = 0")
    box(3, 1, "Burgers", r"u_t + u u_x = 0")
    for name, formula, diag in SECOND:
        box(COLUMN[kind(diag)], 2, name, formula, accent=True)
    box(3, 2, r"Schr\"odinger", r"i u_t + \Delta u = 0")
    box(3, 3, "plate", r"u_{tt} + \Delta^2 u = 0")
