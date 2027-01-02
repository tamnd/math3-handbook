"""A14, Chapter 8, fig:mlc-conditions. The implications between congruence permutable, n-permutable, congruence
modular and congruence distributive varieties, with the terms that express them and the varieties that separate
them. Checked: x - y + z is a Mal'cev operation on Z/4; the terms (z -> y) -> x and (x -> y) -> z satisfy the
identities for n = 3 on {0, 1}; and no ternary operation on {0, 1} that keeps the order is a Mal'cev operation."""

from itertools import product

from mhb.figlib import figure


def imp(a, b):
    return 1 if a == 0 else b


assert all((x - y + y) % 4 == x and (x - x + y) % 4 == y for x in range(4) for y in range(4))
for x, y in product((0, 1), repeat=2):
    assert imp(imp(y, y), x) == x
    assert imp(imp(y, x), x) == imp(imp(x, y), y)
    assert imp(imp(x, x), y) == y
PTS = list(product((0, 1), repeat=3))
for vals in product((0, 1), repeat=8):
    f = dict(zip(PTS, vals))
    mono = all(f[u] <= f[v] for u in PTS for v in PTS if all(s <= t for s, t in zip(u, v)))
    malcev = all(f[(a, a, b)] == b and f[(a, b, b)] == a for a in (0, 1) for b in (0, 1))
    assert not (mono and malcev)

ALT = ("Boxes connected by arrows. At the top left, congruence permutable, with a Mal'cev term. An arrow goes right to "
       "n-permutable, with Hagemann-Mitschke terms. An arrow goes down from congruence permutable to congruence "
       "modular, with Day terms. At the bottom right, congruence distributive, with Jónsson terms, has an arrow left "
       "to congruence modular. Grey notes give examples: groups are congruence permutable and not distributive, "
       "implication algebras are 3-permutable and not congruence permutable, and lattices are distributive and not "
       "congruence permutable.")

BOX = {"cp": (0.0, 1.2), "np": (3.4, 1.2), "cm": (0.0, 0.0), "cd": (3.4, 0.0)}
TEXT = {"cp": ("congruence permutable", "Mal'cev term"), "np": ("n-permutable", "Hagemann-Mitschke terms"),
        "cm": ("congruence modular", "Day terms"), "cd": ("congruence distributive", "Jónsson terms")}


@figure("a14-mlc-conditions", size=(5.0, 1.9), alt=ALT)
def conditions(c):
    for k, (x, y) in BOX.items():
        c.rounded_rect(x - 1.15, y - 0.3, x + 1.15, y + 0.3, 0.1, color="muted")
        c.text((x, y + 0.1), TEXT[k][0], size="scriptsize")
        c.text((x, y - 0.13), TEXT[k][1], size="scriptsize", color="accent")
    c.arrow((1.2, 1.2), (2.2, 1.2))
    c.arrow((0.0, 0.88), (0.0, 0.32))
    c.arrow((2.2, 0.0), (1.2, 0.0))
    c.text((0.0, 1.7), "groups: not distributive", size="scriptsize", color="muted")
    c.text((3.4, 1.7), "implication algebras: 3-permutable, not permutable", size="scriptsize", color="muted")
    c.text((3.4, -0.5), "lattices: not permutable", size="scriptsize", color="muted")
