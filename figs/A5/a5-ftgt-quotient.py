"""A5, Chapter 6, fig:ftgt-quotient. Restriction to a normal intermediate field is a surjection with kernel Gal(L/E).

L = Q(cbrt 2, omega), E = Q(omega). Restriction sends each element of S_3 = Gal(L/Q) to its action on omega: rho
fixes omega and kappa sends omega to omega^2. The kernel is A_3 = <rho> = Gal(L/E) and the image is Gal(E/Q), of
order 2, so Gal(E/Q) = S_3 / A_3. The program checks the restriction on all six elements, with omega -> omega^e
recorded as e in {1, 2}.
"""

from mhb.figlib import figure

# each element rho^a kappa^b acts on omega by omega -> omega^(2^b)
ELEMS = [(a, b) for b in (0, 1) for a in range(3)]
res = {e: (1 if e[1] == 0 else 2) for e in ELEMS}
assert [e for e in ELEMS if res[e] == 1] == [(0, 0), (1, 0), (2, 0)]
assert sorted(set(res.values())) == [1, 2]

ALT = ("Left, a column of six elements of S_3: 1, rho, rho squared in the accent colour, the coset A_3, and "
       "kappa, rho kappa, rho squared kappa, the other coset. Arrows labelled restriction to Q of omega send the "
       "first three to the identity of Gal(Q(omega)/Q) and the other three to the conjugation omega to omega "
       "squared. Below: kernel A_3 equals Gal(L/Q(omega)), and Gal(Q(omega)/Q) is S_3 over A_3.")

NAMES = {(0, 0): "1", (1, 0): r"\rho", (2, 0): r"\rho^2", (0, 1): r"\kappa", (1, 1): r"\rho\kappa",
         (2, 1): r"\rho^2\kappa"}


@figure("a5-ftgt-quotient", size=(4.6, 2.5), alt=ALT)
def quotient(c):
    ys = [1.25, 0.95, 0.65, 0.15, -0.15, -0.45]
    for e, y in zip(ELEMS, ys):
        col = "accent" if e[1] == 0 else "ink"
        c.label((0, y), NAMES[e], pos="center", size="footnotesize", color=col)
        ty = 0.95 if e[1] == 0 else -0.15
        c.arrow((0.3, y), (2.05, ty), color=col, width=0.45)
    c.rounded_rect(-0.32, 0.47, 0.32, 1.43, 0.1, color="accent", width=0.5, dash="dashed")
    c.rounded_rect(-0.32, -0.63, 0.32, 0.33, 0.1, color="muted", width=0.5, dash="dashed")
    c.label((-0.38, 0.95), r"A_3", pos="left", size="footnotesize", color="accent")
    c.label((-0.38, -0.15), r"\kappa A_3", pos="left", size="footnotesize", color="muted")
    c.label((2.15, 0.95), r"\omega \mapsto \omega", pos="right", size="footnotesize", color="accent")
    c.label((2.15, -0.15), r"\omega \mapsto \omega^2", pos="right", size="footnotesize")
    c.text((0, 1.62), r"$S_3 = \mathrm{Gal}(L/\mathbb{Q})$", pos="center", size="footnotesize")
    c.text((2.6, 1.62), r"$\mathrm{Gal}(\mathbb{Q}(\omega)/\mathbb{Q})$", pos="center", size="footnotesize")
    c.text((1.15, 1.42), r"restrict to $\mathbb{Q}(\omega)$", pos="center", size="scriptsize", color="muted")
    c.text((1.3, -0.9), r"kernel $A_3 = \mathrm{Gal}(L/\mathbb{Q}(\omega))$, so "
           r"$\mathrm{Gal}(\mathbb{Q}(\omega)/\mathbb{Q}) \cong S_3/A_3$", pos="center", size="footnotesize")
