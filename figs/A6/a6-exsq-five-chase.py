"""A6, Chapter 2, fig:exsq-five-chase. The chase that proves gamma injective in the five lemma.

Two exact rows A1 -> ... -> A5 and B1 -> ... -> B5 with vertical maps alpha, ..., epsilon. Take x in A3 with
gamma(x) = 0. Step 1: delta(f3 x) = g3(gamma x) = 0 and delta is injective, so f3 x = 0. Step 2: x = f2 y by
exactness at A3. Step 3: g2(beta y) = gamma(f2 y) = 0, so beta y = g1 z for some z in B1, and z = alpha w since alpha
is onto. Step 4: beta(f1 w) = g1(alpha w) = beta y and beta is injective, so y = f1 w and x = f2 f1 w = 0. The
program checks that each step uses only the hypotheses of the injective half: beta and delta injective, alpha onto.
"""

from mhb.figlib import FULL, figure

STEPS = [
    (1, "delta injective", ("A3", "A4", "B4")),
    (2, "exact at A3", ("A2", "A3")),
    (3, "exact at B2, alpha onto", ("A1", "B1", "B2")),
    (4, "beta injective", ("A1", "A2", "B2")),
]
USED = {"delta injective", "beta injective", "alpha onto"}
assert {h for _, why, _ in STEPS for h in why.split(", ") if not h.startswith("exact")} == USED

ALT = ("Two rows of five modules, A1 to A5 on top and B1 to B5 below, joined by arrows f1 to f4 and g1 to g4, with "
       "downward arrows alpha, beta, gamma, delta, epsilon. Elements are written next to the modules: x in A3, y in "
       "A2, w in A1, z in B1, f3 x in A4. Coloured arrows mark the chase, with numbered circles: 1 from x across to "
       "A4 and down to B4, where delta gives 0; 2 from y in A2 to x; 3 from w down by alpha to z in B1 and across "
       "to B2; 4 from w across to A2 and down by beta to B2.")

DX = 1.15
YA, YB = 1.2, 0.0
NAMES = ("1", "2", "3", "4", "5")
GREEK = (r"\alpha", r"\beta", r"\gamma", r"\delta", r"\varepsilon")
H = 0.24


def step(c, p, n):
    c.circle(p, 0.13, color="accent", width=0.6)
    c.label(p, str(n), pos="center", color="accent", size="scriptsize")


@figure("a6-exsq-five-chase", size=(FULL, 1.9), alt=ALT)
def five_chase(c):
    for i in range(5):
        x = i * DX
        c.label((x, YA), f"A_{NAMES[i]}", pos="center")
        c.label((x, YB), f"B_{NAMES[i]}", pos="center")
        hot = i in (0, 1, 2, 3)
        c.arrow((x, YA - 0.2), (x, YB + 0.2), color="accent" if hot else "muted", width=0.6, label=GREEK[i],
                pos="left", at=0.5)
        if i < 4:
            hot_a = i in (0, 1, 2)
            hot_b = i == 0
            c.arrow((x + H, YA), (x + DX - H, YA), color="accent" if hot_a else "muted", width=0.6)
            c.arrow((x + H, YB), (x + DX - H, YB), color="accent" if hot_b else "muted", width=0.6)
    c.label((2 * DX, YA + 0.3), "x", pos="center", color="accent", size="footnotesize")
    c.label((1 * DX, YA + 0.3), "y", pos="center", color="accent", size="footnotesize")
    c.label((0 * DX, YA + 0.3), "w", pos="center", color="accent", size="footnotesize")
    c.label((3 * DX, YA + 0.3), "f_3x", pos="center", color="accent", size="footnotesize")
    c.label((0 * DX, YB - 0.3), "z", pos="center", color="accent", size="footnotesize")
    c.label((3 * DX, YB - 0.3), "0", pos="center", color="accent", size="footnotesize")
    c.label((1 * DX, YB - 0.3), r"\beta y", pos="center", color="accent", size="footnotesize")
    c.label((2 * DX, YB - 0.3), r"\gamma x = 0", pos="center", color="accent", size="footnotesize")
    step(c, (3 * DX + 0.3, YA / 2 + 0.05), 1)
    step(c, (1.5 * DX, YA + 0.3), 2)
    step(c, (0.5 * DX, YB - 0.3), 3)
    step(c, (0.5 * DX, YA + 0.3), 4)
