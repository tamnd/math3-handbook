"""T5, Chapter 9, fig:lwit-mixed. K over the field of fractions K_0 of W(k) over Q_p, with rings and residue fields."""

from mhb.figlib import FULL, figure, tint

ROWS = [("K", r"\mathcal{O}_K = W(k)[\Pi]", "k"), ("K_0", "W(k)", "k"), (r"\mathbb{Q}_p", r"\mathbb{Z}_p = W(\mathbb{F}_p)", r"\mathbb{F}_p")]
assert ROWS[0][2] == ROWS[1][2] != ROWS[2][2]  # the residue field changes only in the lower step

ALT = ("Three columns of three entries. The fields K, K_0, Q_p from top to bottom, the rings O_K = W(k)[Pi], W(k), "
       "Z_p = W(F_p), and the residue fields k, k, F_p. The upper step of the fields is totally ramified of degree e_K, "
       "the lower step has the same uniformizer p.")


@figure("t5-lwit-mixed", size=(0.85 * FULL, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-4.9, 9.6, -4.75, 1.3)
    for x, name in ((0, "field"), (4.6, "ring"), (8.7, "residue field")):
        c.text((x, 0.95), name, pos="center", size="scriptsize", color="muted")
    y = [0.0, -2.1, -4.2]
    for (field, ring, res), v in zip(ROWS, y):
        c.rounded_rect(-0.65, v - 0.38, 0.65, v + 0.38, 0.15, color="accent", width=1.0, fill=tint("accent", 0.8))
        c.label((0, v), field, pos="center", size="small")
        c.label((4.6, v), ring, pos="center", size="footnotesize")
        c.label((8.7, v), res, pos="center", size="footnotesize")
    for x in (0, 4.6, 8.7):
        for a, b in zip(y, y[1:]):
            c.segment((x, a - 0.48), (x, b + 0.48), color="ink" if x == 0 else "muted", width=1.2 if x == 0 else 0.7)
    c.text((-0.35, -0.85), "totally ramified", pos="left", size="scriptsize")
    c.label((-0.35, -1.3), r"\text{degree } e_K", pos="left", size="scriptsize")
    c.label((-0.35, -3.15), r"\text{uniformizer } p", pos="left", size="scriptsize")
