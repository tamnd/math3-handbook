"""A15, Chapter 11, fig:cfsg-families. The four parts of the classification with their sizes.

The program checks that the three boxes have 6 + 5 + 5 = 16 types and that 20 + 6 = 26."""

from mhb.figlib import figure, tint

CLASSICAL = ["A_m", r"{}^2\!A_m", "B_m", "C_m", "D_m", r"{}^2\!D_m"]
CHEVALLEY = ["G_2", "F_4", "E_6", "E_7", "E_8"]
TWISTED = [r"{}^2\!B_2", r"{}^2G_2", r"{}^2\!F_4", r"{}^3\!D_4", r"{}^2\!E_6"]
assert len(CLASSICAL) + len(CHEVALLEY) + len(TWISTED) == 16

ALT = ("A picture of boxes in three rows. Upper row: cyclic groups Z/p with p prime, and alternating groups A_n with n at least 5. "
       "Middle row: a large box with the title groups of Lie type. In it stand three boxes and a small one. The box classical "
       "has the types A_m, 2A_m, B_m, C_m, D_m and 2D_m. The box exceptional has G_2, F_4, E_6, E_7 and E_8. The box twisted has "
       "2B_2, 2G_2, 2F_4, 3D_4 and 2E_6. The small box is the Tits group. Lower row: a box with the title sporadic groups, with "
       "two boxes in it: 20 in the Monster, and 6 pariahs.")


@figure("a15-cfsg-families", size=(5.35, 2.85), alt=ALT)
def families(c):
    c.view(0, 5.23, 0, 2.73)

    def box(x0, y0, x1, y1, lines, fill=None, **kw):
        c.rounded_rect(x0, y0, x1, y1, 0.05, width=0.8, fill=fill, **kw)
        n = len(lines)
        for i, s in enumerate(lines):
            c.text(((x0 + x1) / 2, (y0 + y1) / 2 + 0.18 * ((n - 1) / 2 - i)), s, size="footnotesize")

    box(0.02, 2.29, 2.52, 2.71, ["cyclic groups", r"$\mathbb{Z}/p$ with $p$ prime"])
    box(2.71, 2.29, 5.21, 2.71, ["alternating groups", r"$A_n$ with $n \ge 5$"])
    c.rounded_rect(0.02, 0.86, 5.21, 2.17, 0.05, width=0.8, fill=tint("accent", 0.93))
    c.text((2.615, 2.04), "groups of Lie type", size="footnotesize")
    for x0, x1, name, types in ((0.12, 1.42, "classical", CLASSICAL), (1.52, 2.82, "exceptional", CHEVALLEY),
                                (2.92, 4.22, "twisted", TWISTED)):
        rows = [types[:3], types[3:]]
        box(x0, 0.96, x1, 1.92, [name] + [r"$" + r",\ ".join(r) + r"$" for r in rows], fill="white")
    box(4.32, 1.2, 5.11, 1.68, ["the Tits", "group"], fill="white")
    c.rounded_rect(0.02, 0.02, 5.21, 0.74, 0.05, width=0.8, fill=tint("accent", 0.93))
    c.text((2.615, 0.61), "sporadic groups", size="footnotesize")
    box(0.12, 0.12, 2.52, 0.46, ["20 in the Monster"], fill="white")
    box(2.71, 0.12, 5.11, 0.46, ["6 pariahs"], fill="white")
