"""A14, Chapter 7, fig:hsp-polarity. The groups, the abelian groups and the class E of the groups with xx = 1, and
their equational theories. The map Id reverses inclusion and Mod maps each theory back to its class. Checked: S_3 is
a group that is not abelian, Z/3 is abelian but not in E, and Z/2 x Z/2 is in E and abelian, so the inclusions of
the classes are strict and xy = yx follows from xx = 1 in these groups."""

from itertools import permutations, product

from mhb.figlib import figure

S3 = list(permutations(range(3)))


def comp(p, q):
    return tuple(p[q[i]] for i in range(3))


assert any(comp(p, q) != comp(q, p) for p in S3 for q in S3)                 # S_3 is not abelian
Z3 = range(3)
assert any((a + a) % 3 != 0 for a in Z3)                                       # Z/3 is not in E
V4 = list(product(range(2), repeat=2))


def add(a, b):
    return ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2)


assert all(add(a, a) == (0, 0) for a in V4)                                    # Z/2 x Z/2 is in E
assert all(add(a, b) == add(b, a) for a in V4 for b in V4)

ALT = ("Two rows. Top row: Grp contains Ab, which contains E. Bottom row: Id Grp is contained in Id Ab, which is "
       "contained in Id E. Under each class an arrow marked Id goes down to its theory, and an arrow marked Mod goes "
       "back up. A note says that E is the class of the groups with x x = 1.")


@figure("a14-hsp-polarity", size=(4.6, 1.9), alt=ALT)
def polarity(c):
    cls = [r"\mathrm{Grp}", r"\mathrm{Ab}", r"\mathcal{E}"]
    for k, name in enumerate(cls):
        x = 1.8 * k
        c.label((x, 1.6), name, pos="center")
        c.label((x, 0.0), r"\operatorname{Id} " + name, pos="center")
        c.arrow((x - 0.15, 1.35), (x - 0.15, 0.25), label=r"\operatorname{Id}", pos="left", at=0.5)
        c.arrow((x + 0.15, 0.25), (x + 0.15, 1.35), color="accent", label=r"\operatorname{Mod}", pos="right",
                at=0.5)
        if k < 2:
            c.label((x + 0.9, 1.6), r"\supseteq", pos="center")
            c.label((x + 0.9, 0.0), r"\subseteq", pos="center")
    c.label((1.8, -0.55), r"\mathcal{E} = \operatorname{Mod}(\Sigma_{\mathrm{Grp}} \cup \{xx \approx 1\})",
            pos="center", size="scriptsize")
