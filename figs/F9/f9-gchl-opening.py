"""F9, Chapter 3, fig:gchl-opening. The stages of L as a cone that opens to the right, and the stages of new reals.

The place of a stage on the horizontal axis is only an order. The dots are places of new reals. They come in waves and
stop at omega_1, if V = L.
"""

from mhb.figlib import FULL, figure, tint

OMEGA, ALPHA, W1, W2, END = 1.5, 4.1, 7.2, 9.3, 10.0
# Waves of new reals: each one is (first place, last place, number of dots).
WAVES = [(0.35, 1.3, 5), (1.65, 2.2, 4), (2.6, 3.1, 4), (3.45, 3.9, 4), (4.4, 4.9, 4), (5.25, 5.6, 4), (5.95, 6.25, 4),
         (6.5, 6.75, 4), (6.9, 7.05, 3)]
DOTS = [a + (b - a) * k / (n - 1) for a, b, n in WAVES for k in range(n)]
assert all(x < W1 for x in DOTS) and DOTS == sorted(DOTS)
assert any(ALPHA < x < W1 for x in DOTS) and any(x < ALPHA for x in DOTS)


def half(x):                                   # half the height of the cone at the place x
    return 0.1 + 0.095 * x


ALT = ("A cone that opens to the right. Vertical cuts mark the stages omega, alpha, omega_1 and omega_2. The part up to "
       "alpha is shaded and has the label L_alpha. Dots along the middle stand for new reals. They come in groups, "
       "before alpha and after alpha, up to omega_1. To the right of omega_1 there is no dot.")


@figure("f9-gchl-opening", size=(FULL * 0.95, 1.75), alt=ALT)
def opening(c):
    c.polygon([(0, -half(0)), (ALPHA, -half(ALPHA)), (ALPHA, half(ALPHA)), (0, half(0))], color=None, width=0,
              fill=tint("accent", 0.85))
    for s in (1, -1):
        c.segment((0, s * half(0)), (END, s * half(END)), width=0.8)
    c.segment((0, -half(0)), (0, half(0)), width=0.8)
    for x, name in ((OMEGA, r"\omega"), (ALPHA, r"\alpha"), (W1, r"\omega_1"), (W2, r"\omega_2")):
        main = x == W1
        c.segment((x, -half(x)), (x, half(x)), color="accent" if main else "muted", width=1.4 if main else 0.6)
        c.label((x, -half(END)), name, pos="below", size="footnotesize", gap=4)
    for x in DOTS:
        c.point((x, 0), r=1.4, color="accent")
    c.label((2.9, half(2.9)), r"L_\alpha", pos="above", size="footnotesize", color="accent", gap=5)
    c.text((5.6, half(5.6)), "new reals again and again", pos="above", size="footnotesize", gap=7)
    c.text((8.25, 0), "no new real", pos="center", size="footnotesize")
