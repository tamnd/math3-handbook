"""F7, Chapter 1, fig:ulc-diamond. The diamond property, and why one β-step does not have it.

Left, the diamond property of a relation →: when M → N₁ and M → N₂, some P has N₁ → P and N₂ → P. The given steps are
solid and the steps that the property promises are dashed. Right, the opening term: its two reducts meet at zz, but
(λy.y)z((λy.y)z) needs two steps to get there, because the step at the root made two copies of the redex (λy.y)z. The
program checks with f7kit.reducts that zz is not a one-step reduct of (λy.y)z((λy.y)z) and that the two reducts have
no common one-step reduct, so the one-step relation fails the diamond property on this term.
"""

from f7kit import edge, key, parse, reducts, show, term_node

from mhb.figlib import FULL, figure

M = parse("(λx.xx)((λy.y)z)")
N1, N2 = reducts(M)
assert [show(N1), show(N2)] == ["(λy.y)z((λy.y)z)", "(λx.xx)z"]
R1, R2 = {key(n) for n in reducts(N1)}, {key(n) for n in reducts(N2)}
ZZ = parse("zz")
assert R2 == {key(ZZ)} and key(ZZ) not in R1 and not (R1 & R2)
MID = [n for n in reducts(N1) if key(ZZ) in {key(r) for r in reducts(n)}]
assert [show(n) for n in MID] == ["z((λy.y)z)", "(λy.y)zz"]

H = 1.95
ALT = ("Left, four points M at the top, N1 and N2 at the sides and P at the bottom; solid arrows go from M to N1 and "
       "to N2, dashed arrows from N1 and N2 to P. Right, (λx.xx)((λy.y)z) at the top with arrows to (λy.y)z((λy.y)z) on "
       "the left and (λx.xx)z on the right. From (λx.xx)z one arrow goes to zz at the bottom. From (λy.y)z((λy.y)z) an "
       "arrow goes to z((λy.y)z) and from there to zz, so the left side takes two steps.")


@figure("f7-ulc-diamond", size=(FULL, H), alt=ALT)
def diamond(c):
    c.view(0, FULL, 0, H)
    P = {"M": (0.8, 1.7), "N_1": (0.25, 1.0), "N_2": (1.35, 1.0), "P": (0.8, 0.3)}
    for name, p in P.items():
        c.label(p, name, pos="center")
    g = 0.12
    for a, b, dash in [("M", "N_1", "solid"), ("M", "N_2", "solid"), ("N_1", "P", "dashed"), ("N_2", "P", "dashed")]:
        (ax, ay), (bx, by) = P[a], P[b]
        d = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
        c.arrow((ax + g * (bx - ax) / d, ay + g * (by - ay) / d), (bx - g * (bx - ax) / d, by - g * (by - ay) / d),
                dash=dash, color="accent" if dash == "dashed" else "ink", width=0.6)
    T = {0: (3.65, 1.75), 1: (2.75, 1.2), 2: (4.65, 1.2), 3: (2.75, 0.65), 4: (3.65, 0.15)}
    S = [show(M), show(N1), show(N2), show(MID[0]), "zz"]
    for i, p in T.items():
        term_node(c, p, S[i], color="accent" if i == 4 else "ink")
    for a, b in [(0, 1), (0, 2), (1, 3), (3, 4), (2, 4)]:
        edge(c, T[a], S[a], T[b], S[b], width=0.6)
