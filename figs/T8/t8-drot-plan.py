"""T8, Chapter 8, fig:drot-plan. The proof of Roth's theorem with the order of the choices.

The program checks the choice of the small numbers: gamma > eps/40 for eps = 1/200, ..., 1, with fractions.
"""

from fractions import Fraction as F

from mhb.figlib import figure, tint

for k in range(1, 201):
    eps = F(k, 200)
    eta = eps / 12
    gamma = F(1, 2) - eta - (1 + eta) ** 2 / (2 + eps)
    assert gamma >= 11 * eps / 432 > eps / 40
    assert 10 * (eps / 400) == eps / 40

BOX = [("start", r"\varepsilon"), ("variables", r"m,\ \omega"), ("fractions", r"p_h/q_h"), ("degrees", r"d_h,\ P")]
ALT = ("Four boxes in a row, joined by arrows from left to right: start with epsilon, variables m and omega, fractions p_h/q_h, "
       "degrees d_h and the polynomial P. From the last box one arrow goes up to a box with small values, ind P > epsilon/40, and "
       "one goes down to a box with Roth's lemma, ind P at most epsilon/40. Arrows from these two boxes meet at the word "
       "contradiction on the right.")


def box(c, x0, y0, x1, y1, fill):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=0.7)


@figure("t8-drot-plan", size=(5.3, 2.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(0, 53, -10, 10)
    x = 0.5
    for k, (name, tex) in enumerate(BOX):
        w = 6.4 if k == 0 else 7.6
        box(c, x, -2.9, x + w, 2.9, tint("muted", 0.85) if k == 0 else "white")
        c.text((x + w / 2, 1.3), name, size="footnotesize")
        c.label((x + w / 2, -1.2), tex, pos="center", size="footnotesize")
        if k < 3:
            c.arrow((x + w + 0.15, 0), (x + w + 1.85, 0), color="ink", width=0.8)
        x += w + 2
    end = x - 2
    for s, name, tex in ((1, "small values", r"\mathrm{ind}\,P > \varepsilon/40"), (-1, "Roth's lemma", r"\mathrm{ind}\,P \leq \varepsilon/40")):
        y0, y1 = sorted((s * 3.6, s * 9.4))
        box(c, end + 2.6, y0, 52.4, y1, tint("series1" if s > 0 else "series2", 0.8))
        c.text(((end + 55) / 2, (y0 + y1) / 2 + 1.3), name, size="footnotesize")
        c.label(((end + 55) / 2, (y0 + y1) / 2 - 1.2), tex, pos="center", size="footnotesize")
        c.arrow((end - 2.0, s * 3.0), (end + 2.4, s * 6.4), color="ink", width=0.8)
        c.arrow(((end + 55) / 2, s * 3.5), ((end + 55) / 2, s * 1.3), color="ink", width=0.8)
    c.text(((end + 55) / 2, 0), "contradiction", size="footnotesize")
