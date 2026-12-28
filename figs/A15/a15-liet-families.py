"""A15, Chapter 9, fig:liet-families. The types of the simple groups of Lie type, with the years of the papers."""

from mhb.figlib import FULL, figure

UPPER = ["A_m", "B_m", "C_m", "D_m", "E_6", "E_7", "E_8", "F_4", "G_2"]
LOWER = [("A_m", r"{}^2\!A_m", "1959", 0), ("B_m", r"{}^2\!B_2", "1960", 0), ("D_m", r"{}^2\!D_m", "1959", 0), ("D_m", r"{}^3\!D_4", "1959", 1), ("E_6", r"{}^2\!E_6", "1959", 0),
         ("F_4", r"{}^2\!F_4", "1961", 0), ("G_2", r"{}^2\!G_2", "1961", 0)]
assert len(UPPER) + len(LOWER) == 16
ALT = ("Two rows of boxes. Upper row, with the year 1955 on its left: A_m, B_m, C_m, D_m, E_6, E_7, E_8, F_4, G_2. Lower boxes, joined to the box above them: 2A_m with 1959 below "
       "A_m, 2B_2 with 1960 below B_m, 2D_m and under it 3D_4 with 1959 below D_m, 2E_6 with 1959 below E_6, 2F_4 with 1961 below F_4, and 2G_2 with 1961 below G_2.")


@figure("a15-liet-families", size=(FULL, 2.0), alt=ALT)
def families(c):
    w, h, step = 0.52, 0.36, 1.35
    c.label((-1.25, 0), "1955", pos="center", size="small")
    for i, name in enumerate(UPPER):
        c.rounded_rect(step * i - w, -h, step * i + w, h, 0.12, color="ink", width=0.9)
        c.label((step * i, 0), name, pos="center", size="small")
    for parent, name, year, k in LOWER:
        x, y = step * UPPER.index(parent), -1.35 - 1.42 * k
        c.segment((x, y + 1.35 - h if k == 0 else y + 1.42 - h - 0.42), (x, y + h), color="muted", width=0.9)
        c.rounded_rect(x - w, y - h, x + w, y + h, 0.12, color="accent", width=1.2)
        c.label((x, y), name, pos="center", size="small")
        c.label((x, y - h - 0.24), year, pos="center", size="footnotesize", color="muted")
