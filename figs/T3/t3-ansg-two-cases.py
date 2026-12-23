"""T3, Chapter 8, fig:ansg-two-cases. The two branches of the proof of Siegel's theorem. A drawing without numbers."""
from mhb.figlib import FULL, figure, tint

ALT = ("A tree of boxes. The top box asks whether some real L-function has a zero between one minus delta and 1. The left "
       "branch, no, leads to a lower bound for all characters, and then to a constant that depends only on delta. The right "
       "branch, yes, leads to a fixed character with a modulus and a zero, then to a constant that contains both. Its box "
       "has a dashed edge, since the two numbers are not known.")
LEFT, RIGHT, W, H = 2.45, 7.75, 2.3, 0.5
ROWS = [(3.15, "Case 1", r"$\zeta(1-\delta)\, L(1-\delta, \chi) < 0$ for all $\chi$",
         "Case 2", r"fix $\chi_1$ with $q_1$ and $L(\beta_1, \chi_1) = 0$"),
        (1.55, "Bound for each $\\chi$", r"$L(1, \chi) \ge C\, q^{-\varepsilon}$",
         r"Bound for each $\chi \neq \chi_1$", r"$L(1, \chi) \ge C' q^{-\varepsilon}$, from $F(\beta_1) = 0$"),
        (-0.05, r"$C$ contains only $\delta$", "one can compute it",
         r"$C'$ contains $\delta$, $q_1$ and $\beta_1$", "nobody knows it")]


def box(c, x, y, w, one, two, dash="solid", fill=None):
    c.polygon([(x - w, y - H), (x + w, y - H), (x + w, y + H), (x - w, y + H)], fill=fill, color="ink", width=0.7, dash=dash)
    c.text((x, y + 0.21), one, size="footnotesize")
    c.text((x, y - 0.23), two, size="footnotesize")


@figure("t3-ansg-two-cases", size=(FULL * 0.95, 3.0), aspect="auto", alt=ALT)
def two_cases(c):
    box(c, 5.1, 4.75, 3.1, r"Is there a real primitive $\chi_1$ with $q_1 > 1$",
        r"and a zero of $L(s, \chi_1)$ in $[1 - \delta, 1)$?")
    c.arrow((3.6, 4.25), (LEFT, 3.15 + H), width=0.7)
    c.arrow((6.6, 4.25), (RIGHT, 3.15 + H), width=0.7)
    c.text((2.95, 4.0), "no", pos="left", size="footnotesize", gap=5)
    c.text((7.25, 4.0), "yes", pos="right", size="footnotesize", gap=5)
    for k, (y, a, b, p, q) in enumerate(ROWS):
        box(c, LEFT, y, W, a, b, fill=tint("accent", 0.85) if k == 2 else None)
        box(c, RIGHT, y, W, p, q, dash="dashed" if k == 2 else "solid")
        if k:
            for x in (LEFT, RIGHT):
                c.arrow((x, ROWS[k - 1][0] - H), (x, y + H), width=0.7)
