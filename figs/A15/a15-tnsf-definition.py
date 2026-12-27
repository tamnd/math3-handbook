"""A15, Chapter 4, fig:tnsf-definition. Three cosets, their representatives, and the corrections of an element g.

The model is G = Z/12 with H = {0, 3, 6, 9} and g = 1. The height of the element r + 3k is k, for r = 0, 1, 2."""

from mhb.figlib import FULL, figure, tint

REP = [0, 1 + 3 * 2, 2 + 3 * 1]      # t_1, t_2, t_3
IMG = [(t + 1) % 12 for t in REP]     # g t_i
assert [t % 3 for t in REP] == [0, 1, 2] and [t % 3 for t in IMG] == [1, 2, 0]
assert all((IMG[i] - REP[(i + 1) % 3]) % 3 == 0 and IMG[i] != REP[(i + 1) % 3] for i in range(3))
ALT = ("Four tall boxes in a row, for the cosets of t1, t2 and t3, and the coset of t1 again with a dashed frame. Each box has four "
       "places for elements. In each box a filled dot is the representative. An arrow with the letter g goes from the filled dot of each "
       "of the first three boxes to a hollow dot in the next box. In that box a vertical arrow goes from the representative to the hollow dot, with the label h1, h2 or h3 of g.")


@figure("a15-tnsf-definition", size=(FULL, 2.7), alt=ALT)
def definition(c):
    dx, dy = 3.3, 0.95
    for j in range(4):
        x, r = j * dx, j % 3
        c.rounded_rect(x - 0.72, -0.5, x + 0.72, 3 * dy + 0.5, 0.2, color="muted", width=0.8, fill=tint("accent", 0.9),
                       dash="dashed" if j == 3 else "solid")
        c.label((x, -0.85), f"t_{r + 1}H", pos="center", size="small")
        for k in range(4):
            c.point((x, k * dy), color="muted", r=0.9)
        y = dy * (REP[r] // 3)
        c.point((x, y), color="accent", r=3.2)
        up = j == 0 or IMG[j - 1] // 3 > REP[r] // 3
        c.label((x - 0.1, y - 0.02 if j == 0 else y + (-0.18 if up else 0.18)), f"t_{r + 1}", pos="left", size="small")
        if j:
            z = dy * (IMG[j - 1] // 3)
            c.arrow((x, y + (0.12 if up else -0.12)), (x, z + (-0.13 if up else 0.13)), color="accent", width=1.3)
            c.label((x + 0.02, (y + z) / 2), f"h_{j}(g)", pos="right", size="scriptsize")
            c.point((x, z), color="ink", r=3.2, hollow=True)
            c.label((x + 0.1, z + (0.14 if up else -0.14)), f"gt_{j}", pos="right", size="small")
            w = dy * (REP[j - 1] // 3)
            c.arrow((x - dx + 0.14, w), (x - 0.14, z), width=0.9)
            c.label((x - dx / 2, (w + z) / 2 + 0.05), "g", pos="above", size="small")
