"""A15, Chapter 5, fig:fusn-frobenius. The five statements of the theorem of Frobenius and the circle of the proof."""

from mhb.figlib import FULL, figure, tint

ALT = ("Five numbered boxes and arrows in a circle. Upper row: 1, G is p-nilpotent; 2, all N_G(Q) are p-nilpotent; 3, all N_G(Q)/C_G(Q) are p-groups. Lower row: 5, fused "
       "elements are conjugate in P, on the left; 4, P controls fusion, on the right. The arrows go 1 to 2, 2 to 3, 3 to 4 with the word Alperin, 4 to 5, and a thick arrow 5 to 1 with the "
       "words focal subgroup.")
W, H = 1.55, 0.62


@figure("a15-fusn-frobenius", size=(FULL, 2.4), alt=ALT)
def frobenius(c):
    at = {1: (0, 2.4), 2: (4.6, 2.4), 3: (9.2, 2.4), 4: (9.2, 0), 5: (0, 0)}
    text = {1: [("G", True), (r"p\text{-nilpotent}", True)], 2: [("N_G(Q)", True), (r"p\text{-nilpotent}", True)], 3: [("N_G(Q)/C_G(Q)", True), (r"p\text{-groups}", True)],
            4: [("P", True), ("controls fusion", False)], 5: [("fused elements are", False), (r"\text{conjugate in }P", True)]}
    for k, (x, y) in at.items():
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.15, color="ink", width=0.8, fill=tint("accent", 0.85) if k == 1 else "white")
        for i, (t, m) in enumerate(text[k]):
            c.label((x, y + 0.26 - 0.52 * i), t, pos="center", size="small", math=m)
        c.label((x - W, y + H), str(k), pos="above right", size="small", color="accent", gap=1.5)
    c.arrow((W + 0.12, 2.4), (4.6 - W - 0.12, 2.4), width=1.1)
    c.arrow((4.6 + W + 0.12, 2.4), (9.2 - W - 0.12, 2.4), width=1.1)
    c.arrow((9.2, 2.4 - H - 0.1), (9.2, H + 0.1), width=1.1)
    c.text((9.08, 1.2), "Alperin", pos="left", size="small")
    c.arrow((9.2 - W - 0.12, 0), (W + 0.12, 0), width=1.1)
    c.arrow((0, H + 0.1), (0, 2.4 - H - 0.1), width=2.2, color="accent")
    c.text((0.15, 1.2), "focal subgroup", pos="right", size="small", color="accent")
