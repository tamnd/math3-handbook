"""N16, Chapter 9, fig:orn-k. The places that the sigma-algebras sigma^n K of a two-sided shift know.

K knows the symbols at the places i >= 0, and sigma^n K those at the places i >= -n. The program finds the places from the rule
(sigma^n x)_i = x_(i+n) and asserts that the families grow with n.
"""

from mhb.figlib import FULL, figure, tint

LO, HI = -5, 7
KNOWN = {}
for n in range(-4, 4):
    # B in K depends on z_i, i >= 0. The set sigma^n B holds x with sigma^-n x in B, and (sigma^-n x)_i = x_(i-n).
    KNOWN[n] = {i - n for i in range(0, 40) if LO <= i - n <= HI}
    assert KNOWN[n] == {i for i in range(LO, HI + 1) if i >= -n}
for n in range(-4, 3):
    assert KNOWN[n] < KNOWN[n + 1]
ROWS = (3, 1, 0, -1, -4)

ALT = ("Five bars above a line with the places from -5 to 7. Each bar goes on to the right without an end. The first starts at "
       "-3, the next at -1, 0, 1 and 4.")


@figure("n16-orn-k", size=(FULL * 0.95, 2.0), aspect="auto", alt=ALT)
def past(c):
    names = {3: r"\sigma^3\mathcal{K}", 1: r"\sigma\mathcal{K}", 0: r"\mathcal{K}", -1: r"\sigma^{-1}\mathcal{K}",
             -4: r"\sigma^{-4}\mathcal{K}"}
    for k, n in enumerate(ROWS):
        y = 5.0 - k
        a = min(KNOWN[n]) - 0.35
        c.polygon([(a, y - 0.3), (HI + 0.6, y - 0.3), (HI + 0.6, y + 0.3), (a, y + 0.3)],
                  fill=tint("accent", 0.7 if n == 0 else 0.85), color=None)
        c.segment((a, y - 0.3), (a, y + 0.3), color="accent", width=1.4)
        c.arrow((HI + 0.1, y), (HI + 1.1, y), color="accent", width=0.9)
        c.label((LO - 0.8, y), names[n], pos="left")
    c.segment((LO - 0.4, 0.25), (HI + 1.0, 0.25), color="ink", width=0.7)
    for i in range(LO, HI + 1):
        c.tick((i, 0.25), (0, 1))
        c.label((i, 0.25), f"x_{{{i}}}", pos="below", size="footnotesize", gap=4)
