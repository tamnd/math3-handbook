"""G17, Chapter 2, fig:qiso-table.

Groups of the book in boxes, one box for each class of quasi-isometric groups that occurs. A full line joins
commensurable groups, the dashed line the two wreath products. All coordinates are in centimetres on the page.
"""

from mhb.figlib import FULL, figure

# box: (x0, x1, y), names with their x, dashed or not
BOXES = [
    (0.0, 3.0, 3.6, [(0.6, r"\mathbb{Z}"), (2.3, r"D_\infty")], False),
    (3.4, 7.2, 3.6, [(4.1, r"\mathbb{Z}^2"), (6.3, r"\pi_1(K)")], False),
    (7.6, 9.9, 3.6, [(8.75, r"\mathbb{Z}^3")], False),
    (10.3, 13.0, 3.6, [(11.65, r"H(\mathbb{Z})")], False),
    (0.0, 8.2, 1.8, [(0.6, "F_2"), (1.95, "F_3"), (3.9, r"SL(2, \mathbb{Z})"),
                     (6.6, r"\mathbb{Z}/2 * \mathbb{Z}/2 * \mathbb{Z}/2")], False),
    (8.6, 13.0, 1.8, [(9.6, r"\pi_1(M_2)"), (12.0, r"\pi_1(M_3)")], False),
    (0.0, 4.4, 0.0, [(1.0, "BS(1, 2)"), (3.4, "BS(1, 4)")], False),
    (4.8, 7.2, 0.0, [(6.0, "BS(1, 3)")], False),
    (7.6, 13.0, 0.0, [(8.8, r"\mathbb{Z}/60 \wr \mathbb{Z}"), (11.9, r"A_5 \wr \mathbb{Z}")], True),
]
HALF = {r"\mathbb{Z}": 0.2, r"D_\infty": 0.32, r"\mathbb{Z}^2": 0.27, r"\pi_1(K)": 0.5, "F_2": 0.27, "F_3": 0.27,
        r"SL(2, \mathbb{Z})": 0.68, r"\mathbb{Z}/2 * \mathbb{Z}/2 * \mathbb{Z}/2": 1.18, r"\pi_1(M_2)": 0.62,
        r"\pi_1(M_3)": 0.62, "BS(1, 2)": 0.72, "BS(1, 4)": 0.72, r"\mathbb{Z}/60 \wr \mathbb{Z}": 0.75,
        r"A_5 \wr \mathbb{Z}": 0.55}
ALT = ("Nine boxes in three rows with names of groups. First row: Z and the infinite dihedral group; Z2 and the group of "
       "the Klein bottle; Z3; the Heisenberg group. Second row: F2, F3, SL(2, Z) and the free product of three groups of "
       "order 2; the groups of the surfaces of genus 2 and 3. Third row: BS(1, 2) and BS(1, 4); BS(1, 3); two wreath "
       "products joined by a dashed line. All other lines are full.")


@figure("g17-qiso-table", size=(FULL, 2.05), alt=ALT)
def table(a):
    a.view(-0.05, 13.05, -0.6, 4.2)
    for x0, x1, y, names, dashed in BOXES:
        a.rounded_rect(x0, y - 0.5, x1, y + 0.5, 0.18, color="muted", width=0.7)
        for (u, s), (v, t) in zip(names, names[1:]):
            a.path([(u + HALF[s] + 0.08, y), (v - HALF[t] - 0.08, y)], color="accent", width=1.1,
                   dash="dashed" if dashed else "solid")
        for u, s in names:
            a.label((u, y), s, pos="center", gap=0)
