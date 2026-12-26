"""T8, Chapter 8, fig:drot-induction. One step of the induction in Roth's lemma.

The program checks W = U0 V0 for P = x^2 y + y^2 with phi = (x^2, 1) and psi = (y, y^2) on a grid of integers.
"""

from mhb.figlib import figure, tint

for x in range(-4, 5):
    for y in range(-4, 5):
        P, Px, Py, Pxy = x * x * y + y * y, 2 * x * y, x * x + 2 * y, 2 * x
        U0 = x * x * 0 - 1 * 2 * x
        V0 = y * 2 * y - y * y * 1
        assert P * Pxy - Py * Px == U0 * V0 == -2 * x * y * y

ALT = ("A box on the left with P in the variables x_1 to x_m and the index theta. An arrow goes to a middle box with the Wronskian W, "
       "a constant times U V. From there two arrows go to the right. The upper one leads to U in x_1 to x_(m-1), the lemma for m - 1. "
       "The lower one leads to V in x_m, Gauss's lemma. Under the first two boxes stands: large index of P, large index of W.")


def box(c, x0, y0, x1, y1, fill):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=0.7)


@figure("t8-drot-induction", size=(5.3, 1.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(0, 53, -9.5, 9.5)
    box(c, 0.5, -3.2, 12.5, 3.2, tint("muted", 0.85))
    c.label((6.5, 1.4), r"P(x_1, \dots, x_m)", pos="center", size="footnotesize")
    c.label((6.5, -1.3), r"\mathrm{ind}\,P = \theta", pos="center", size="footnotesize")
    c.arrow((12.7, 0), (17.3, 0), color="ink", width=0.8)
    c.text((15, 1.3), "split", size="scriptsize", color="muted")
    box(c, 17.5, -3.2, 29.5, 3.2, "white")
    c.text((23.5, 1.4), "Wronskian", size="footnotesize")
    c.label((23.5, -1.3), r"W = uv\,UV", pos="center", size="footnotesize")
    for s, tex, name, bound in ((1, r"U(x_1, \dots, x_{m-1})", r"the lemma for $m - 1$", "series1"), (-1, "V(x_m)", "Gauss's lemma", "series2")):
        y0, y1 = sorted((s * 1.6, s * 8.4))
        box(c, 34.5, y0, 52.5, y1, tint(bound, 0.8))
        c.label((43.5, (y0 + y1) / 2 + 1.5), tex, pos="center", size="footnotesize")
        c.text((43.5, (y0 + y1) / 2 - 1.4), name, size="footnotesize")
        c.arrow((29.7, s * 1.2), (34.3, s * 4.6), color="ink", width=0.8)
    c.path([(6.5, -3.5), (6.5, -6), (22.8, -6)], color="muted", width=0.8)
    c.arrow((22.8, -6), (22.8, -3.5), color="muted", width=0.8)
    c.text((14.6, -7.4), "large index of P, large index of W", size="scriptsize", color="muted")
