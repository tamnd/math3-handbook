"""S15, Chapter 1, fig:exp-power-grid.

(a) The power (a^4)^3 as a grid of 3 rows and 4 columns of factors a; each row is one factor a^4, and the grid holds
3 * 4 = 12 factors. (b) The power (ab)^3: three pairs ab in a row, and below them the same six factors sorted into a
row of three a (a^3) and a row of three b (b^3).
"""
from mhb.figlib import FULL, figure, style

R, C = 3, 4
assert R * C == 12
B = 0.6


def box(c, x, y, t, shade=None, color="ink"):
    c.polygon([(x, y), (x + B, y), (x + B, y + B), (x, y + B)], fill=shade, color=color, width=style.VECTOR)
    c.label((x + B / 2, y + B / 2), t, pos="center")


@figure("s15-exp-power-grid", size=(FULL, 2.2), panels=2, share=False, ratios=(1.1, 1), alt="Left: a grid of 3 rows with 4 boxes a in each row; each row is labelled a to the 4. Right: three pairs a b in a row; under them, the three a in one row and the three b in another row.")
def power_grid(p, q):
    for r in range(R):
        for k in range(C):
            box(p, k * 0.8, -r * 0.8, "a", shade="accent!25" if r == 0 else None,
                color="accent" if r == 0 else "ink")
        p.label((C * 0.8 - 0.05, -r * 0.8 + B / 2), "a^4", pos="right", size="footnotesize")
    p.brace((0, B + 0.12), ((C - 1) * 0.8 + B, B + 0.12), r"4 \text{ factors}", size="footnotesize")
    p.brace((-0.12, -(R - 1) * 0.8), (-0.12, B), r"3 \text{ rows}", size="footnotesize")
    p.caption = r"$\left(a^4\right)^3 = a^{12}$"
    for k in range(3):
        x = k * 1.5
        box(q, x, 0, "a", shade="accent!25", color="accent")
        box(q, x + 0.65, 0, "b")
    for k in range(3):
        box(q, 0.4 + k * 0.8, -1.4, "a", shade="accent!25", color="accent")
        box(q, 0.4 + k * 0.8, -2.2, "b")
    q.label((0.4 + 2 * 0.8 + B, -1.4 + B / 2), "a^3", pos="right", size="footnotesize")
    q.label((0.4 + 2 * 0.8 + B, -2.2 + B / 2), "b^3", pos="right", size="footnotesize")
    q.arrow((1.9, -0.2), (1.9, -0.6), color="muted", width=style.CONSTR)
    q.label((3 * 1.5 - 0.2, B / 2), "", pos="right")
    q.caption = r"$(ab)^3 = a^3 b^3$"
