"""D14, Chapter 7, fig:shrp-scale. Approximate and exact counting next to the levels of the hierarchy."""

from mhb.figlib import FULL, figure, tint

NAMES = [r"\mathrm{P}", r"\mathrm{NP}", r"\Delta_2^p", r"\Sigma_2^p", r"\Delta_3^p", r"\Sigma_3^p", r"\cdots", r"\mathrm{PH}",
         r"\mathrm{P}^{\mathrm{\#P}}", r"\mathrm{PSPACE}"]
X = [0.0, 1.5, 3.0, 4.5, 6.0, 7.5, 8.85, 10.2, 11.9, 14.0]
HALF = [0.45, 0.5, 0.45, 0.45, 0.45, 0.45, 0.35, 0.5, 0.6, 0.85]
APPROX, EXACT = 4, 8
assert len(NAMES) == len(X) == len(HALF)
assert all(b - a > HALF[i] + HALF[i + 1] for i, (a, b) in enumerate(zip(X, X[1:])))

ALT = ("A row of classes from left to right, joined by arrows: P, NP, Delta 2, Sigma 2, Delta 3, Sigma 3, dots, PH, P with an oracle "
       "in sharp P, and PSPACE. A bracket over the classes from P to PH has the label levels of the hierarchy. The box of Delta 3 "
       "is shaded, and an arrow from below with the label approximate counting points to it. The box of P with an oracle in sharp P "
       "is shaded too, and an arrow with the label exact counting points to it.")


@figure("d14-shrp-scale", size=(FULL, 1.35), alt=ALT)
def scale(c):
    for i in range(len(X) - 1):
        c.arrow((X[i] + HALF[i], 0), (X[i + 1] - HALF[i + 1], 0), color="muted", width=0.8)
    for i, (x, h) in enumerate(zip(X, HALF)):
        if NAMES[i] != r"\cdots":
            on = i in (APPROX, EXACT)
            c.rounded_rect(x - h, -0.36, x + h, 0.36, 0.1, fill=tint("accent", 0.75) if on else "white",
                           color="accent" if on else "muted", width=0.9)
        c.label((x, 0), NAMES[i], pos="center", size="footnotesize")
    for i, words in ((APPROX, "approximate counting"), (EXACT, "exact counting")):
        c.arrow((X[i], -1.15), (X[i], -0.45), color="accent", width=1.0)
        c.text((X[i], -1.45), words, pos="center", size="footnotesize")
    a, b, y = X[0] - 0.45, X[7] + 0.5, 0.75
    c.path([(a, y - 0.2), (a, y), (b, y), (b, y - 0.2)], color="muted", width=0.8)
    c.text(((a + b) / 2, y + 0.3), "levels of the hierarchy", pos="center", size="footnotesize", color="muted")
    c.view(-0.6, 15.0, -1.75, 1.35)
