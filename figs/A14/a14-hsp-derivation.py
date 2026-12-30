"""A14, Chapter 7, fig:hsp-derivation. The derivation of ex:hsp-group-derivation as a chain w = w1 = w(x^-1 x) =
(w x^-1) x = 1x = x with w = (x^-1)^-1, each link marked by its rules and its axiom. Checked: each identity of the
chain holds in the group S_3 for every x, and the lines of the links (3, 3, 3, 2 and 1) and the 4 uses of
transitivity make the 16 lines of the example."""

from itertools import permutations

from mhb.figlib import figure

S3 = list(permutations(range(3)))
E = (0, 1, 2)


def mul(p, q):
    return tuple(p[q[i]] for i in range(3))


def inv(p):
    r = [0, 0, 0]
    for i, pi in enumerate(p):
        r[pi] = i
    return tuple(r)


def chain(x):
    w = inv(inv(x))
    return [w, mul(w, E), mul(w, mul(inv(x), x)), mul(mul(w, inv(x)), x), mul(E, x), x]


for x in S3:
    vals = chain(x)
    assert all(v == vals[0] for v in vals)

NODES = [r"w", r"w1", r"w(x^{-1}x)", r"(wx^{-1})x", r"1x", r"x"]
LINKS = [("5, 2", r"x1 \approx x", 3), ("2, 4", r"x^{-1}x \approx 1", 3), ("5, 2", r"(xy)z \approx x(yz)", 3),
         ("5, 4", r"x^{-1}x \approx 1", 2), ("axiom", r"1x \approx x", 1)]
assert len(LINKS) == len(NODES) - 1 and sum(n for *_, n in LINKS) + (len(LINKS) - 1) == 16

ALT = ("A chain of six terms in a row: w, w1, w(x inverse x), (w x inverse)x, 1x and x, with an approximately equal "
       "sign between neighbours. Above each link are the rules that give it: 5 and 2, 2 and 4, 5 and 2, 5 and 4, and "
       "an axiom. Below each link is the axiom it uses: x1 = x, x inverse x = 1, (xy)z = x(yz), x inverse x = 1, and "
       "1x = x. A note says that four uses of rule 3 join the links.")


@figure("a14-hsp-derivation", size=(5.3, 1.3), alt=ALT)
def derivation(c):
    xs = [1.05 * k for k in range(len(NODES))]
    for x, t in zip(xs, NODES):
        c.label((x, 0.0), t, pos="center")
    for (x0, x1), (rules, ax, _) in zip(zip(xs, xs[1:]), LINKS):
        m = (x0 + x1) / 2
        c.label((m, 0.0), r"\approx", pos="center")
        c.text((m, 0.4), "rule " + rules if rules != "axiom" else "axiom", size="scriptsize", color="accent")
        c.label((m, -0.45), ax, pos="center", size="scriptsize", color="muted")
    c.text((xs[-1] / 2, 0.8), "four uses of rule 3 join the links", size="scriptsize")
