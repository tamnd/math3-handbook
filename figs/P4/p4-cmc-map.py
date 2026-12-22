"""P4, Chapter 2, fig:cmc-map. The chapter in one diagram.

Boxes for the kinds of irreducible chains on a countable set and for the two limit theorems, with arrows labelled by
the conditions and tools that lead from one to the next. The program checks that the boxes do not overlap.
"""

from mhb.figlib import FULL, figure

W, H = 2.5, 0.62
BOX = {
    "irr": (0.0, 0.0, r"\text{irreducible}"),
    "tr": (3.6, 0.95, r"\text{transient}"),
    "rec": (3.6, -0.95, r"\text{recurrent}"),
    "null": (7.2, 0.0, r"\text{null recurrent}"),
    "pos": (7.2, -1.9, r"\text{positive recurrent}"),
    "erg": (10.8, -1.0, r"\text{ergodic theorem}"),
    "conv": (10.8, -2.8, r"P^n(x, y) \to \pi(y)"),
}
for i, (x, y, _) in BOX.items():
    for j, (u, v, _) in BOX.items():
        if i < j:
            assert abs(x - u) >= W or abs(y - v) >= H, (i, j)

ARROWS = [("irr", "tr"), ("irr", "rec"), ("rec", "null"), ("rec", "pos"), ("pos", "erg"), ("pos", "conv")]
NOTES = {
    "tr": (r"\sum_n P^n(x, x) < \infty", "above"),
    "rec": (r"\sum_n P^n(x, x) = \infty", "below"),
    "null": (r"m_x = \infty", "above"),
    "pos": (r"m_x < \infty, \ \pi(x) = 1/m_x", "below"),
    "erg": (r"\text{by excursions}", "above"),
    "conv": (r"\text{if aperiodic, by coupling}", "below"),
}

ALT = ("A tree of rounded boxes from left to right. Irreducible splits into transient (sum of P^n(x,x) finite) and "
       "recurrent (sum infinite). Recurrent splits into null recurrent (m_x infinite) and positive recurrent (m_x "
       "finite), which has the stationary law 1/m_x. Positive recurrent leads by excursions to the ergodic theorem "
       "and, when aperiodic, by coupling to the convergence of P^n(x, y) to pi(y).")


@figure("p4-cmc-map", size=(FULL, 2.3), aspect="equal", alt=ALT)
def chapter_map(c):
    c.view(-1.4, 12.2, -3.6, 1.8)
    for key, (x, y, text) in BOX.items():
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.12,
                       color="series1" if key in ("pos", "erg", "conv") else "ink", width=0.6)
        c.label((x, y), text, pos="center", size="footnotesize")
        if key in NOTES:
            note, side = NOTES[key]
            c.label((x, y + (H / 2 if side == "above" else -H / 2)), note, pos=side, size="scriptsize")
    for a, b in ARROWS:
        x0, y0, _ = BOX[a]
        x1, y1, _ = BOX[b]
        c.arrow((x0 + W / 2, y0), (x1 - W / 2, y1), width=0.6)
    c.label((3.6 + W / 2 + 0.1, 0.95), r"V_y(n)/n \to 0", pos="right", size="scriptsize")
    c.label((7.2 + W / 2 + 0.1, 0.0), r"V_y(n)/n \to 0", pos="right", size="scriptsize")
