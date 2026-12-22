"""T2, Chapter 9, fig:cyfd-proof. The steps of the proof of the first case for a regular prime p >= 5.

The program checks the last step by a direct calculation for p = 5, 7, 11 and 13. For every k and every x, y modulo p with
p not dividing xy(x + y) and x different from y, the element x + zeta y - zeta^k x - zeta^(k-1) y has a coefficient 0 and
another coefficient that p does not divide. So p does not divide the element.
"""

from mhb.figlib import FULL, figure, tint

for p in (5, 7, 11, 13):
    for k in range(p):
        for x in range(1, p):
            for y in range(1, p):
                if x == y or (x + y) % p == 0:
                    continue
                a = [0] * p
                for i, s in ((0, x), (1, y), (k, -x), (k - 1, -y)):
                    a[i % p] += s
                assert 0 in a and any(t % p for t in a)

STEPS = [
    (r"x^p + y^p = z^p,\quad p \nmid xyz", None),
    (r"x^p + y^p + z^p = 0,\quad x \not\equiv y,\quad p \nmid x + y", r"\text{signs, common factors, choice of } x \text{ and } y"),
    (r"\textstyle\prod_i (x + \zeta^i y) = (-z)^p", r"\text{factorization in } \mathbb{Z}[\zeta]"),
    (r"(x + \zeta y) = \mathfrak{a}^p", r"\text{coprime factors, unique factorization of ideals}"),
    (r"x + \zeta y = u\alpha^p", r"p \text{ is regular}"),
    (r"x + \zeta y - \zeta^k x - \zeta^{k-1} y \equiv 0 \ (\mathrm{mod}\ p)", r"\text{Kummer's lemma on units}"),
    (r"p \mid x \text{ or } p \mid y \text{ or } x \equiv y", r"\text{integral basis of } p - 1 \text{ powers of } \zeta"),
]
assert sum("regular" in (s[1] or "") for s in STEPS) == 1

ALT = ("Seven boxes from top to bottom, joined by arrows: the equation, the symmetric equation with x not congruent to y, "
       "the product of the factors, the ideal of x + zeta y as a p-th power, x + zeta y as a unit times a p-th power, a "
       "congruence with four terms modulo p, and the contradiction. The arrow from the ideal to the number has the label: p "
       "is regular.")
H, DY = 0.56, 1.0


@figure("t2-cyfd-proof", size=(FULL, 3.55), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.0, 3.0, -0.35, 6.35)
    for k, (box, why) in enumerate(STEPS):
        y = 6 - DY * k
        ideal = "mathfrak" in box
        last = k in (0, len(STEPS) - 1)
        c.polygon([(-2.95, y - H / 2), (2.95, y - H / 2), (2.95, y + H / 2), (-2.95, y + H / 2)],
                  fill=tint("accent", 0.8) if ideal else tint("ink", 0.92) if last else "white", color="accent" if ideal else "muted", width=0.7)
        c.label((0, y), box, pos="center", size="footnotesize")
        if why:
            hot = "regular" in why
            c.arrow((0, y + DY - H / 2 - 0.02), (0, y + H / 2 + 0.02), color="accent" if hot else "ink", width=1.2 if hot else 0.8)
            c.label((0.2, y + DY / 2), why, pos="right", size="scriptsize", color="accent" if hot else "ink")
