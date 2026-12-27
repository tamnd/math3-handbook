"""F13, Chapter 4, fig:gent-induction. The derivation of the axiom of induction as a comb. The tooth number n is made of n
pairs of steps, and the program counts its height.
"""

from mhb.figlib import FULL, figure

TEETH = 5


def tooth(n):
    """The rules of the tooth number n from the top to the bottom."""
    return [r"\wedge", r"\exists"] * n


assert [len(tooth(n)) for n in range(TEETH)] == [0, 2, 4, 6, 8]
STEP = 0.29

HI = 1.82
ALT = ("A long bar with the word omega-rule and the sequent not X(0), E, for all x X(x) below it, with the height omega. "
       "Above the bar stand five vertical chains and then dots. The chain number n ends at the bottom with X(n). It has one "
       "point for an axiom at its top and 2n steps below it, which carry the signs and, exists in turn. So the chains have "
       "the heights 0, 2, 4, 6 and 8.")


@figure("f13-gent-induction", size=(0.95 * FULL, HI), alt=ALT)
def induction(c):
    W, H = (0.95 * FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    d, x0, y = 2.08, 1.15, 1.3
    c.segment((0.4, y - 0.38), (W - 1.35, y - 0.38), width=0.8)
    c.text((W - 1.25, y - 0.38), "ω-rule", pos="right", size="footnotesize", color="accent", gap=0)
    mid = (0.4 + W - 1.35) / 2
    c.label((mid, y - 0.78), r"\neg X(0), \ E, \ \forall x \, X(x)", pos="center", size="small")
    c.label((mid + 2.0, y - 0.78), r"\text{height } \omega", pos="right", size="footnotesize", color="muted", gap=0)
    for n in range(TEETH):
        x, base = x0 + n * d, y + 0.42
        c.label((x, y), "X(%d)" % n, pos="center", size="small")
        rules = tooth(n)
        top = base + len(rules) * STEP
        if rules:
            c.segment((x, base), (x, top), width=0.7)
        for k, r in enumerate(reversed(rules)):
            c.point((x, base + k * STEP), r=1.4)
            c.label((x + 0.12, base + (k + 0.5) * STEP), r, pos="right", size="scriptsize", color="accent", gap=0)
        c.point((x, top), r=2.0, hollow=True)
        c.label((x - 0.2, (base + top) / 2), str(len(rules)), pos="left", size="footnotesize", color="muted", gap=0)
        assert top + 0.1 < H
    c.label((x0 + 4.65 * d, y), r"\cdots", pos="center", size="small")
