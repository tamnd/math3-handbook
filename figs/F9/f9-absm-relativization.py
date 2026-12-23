"""F9, Chapter 1, fig:absm-relativization. The formula "for all x there is y with x in y" and its relativization to M.

Both formulas are trees. The program relativizes the left tree by the recursion of the definition, and checks that
the result has one more leaf for each quantifier.
"""

from mhb.figlib import FULL, figure, tint

PHI = ("all", "x", ("ex", "y", ("in", "x", "y")))


def relativize(f):
    if f[0] == "in":
        return f
    q, v, g = f
    return (q, v, ("guard", v), relativize(g))


def quantifiers(f):
    return 0 if f[0] == "in" else 1 + quantifiers(f[-1])


def guards(f):
    return 0 if f[0] == "in" else 1 + guards(f[-1])


PHI_M = relativize(PHI)
assert PHI_M == ("all", "x", ("guard", "x"), ("ex", "y", ("guard", "y"), ("in", "x", "y")))
assert quantifiers(PHI) == guards(PHI_M) == 2

SIGN = {"all": r"\forall", "ex": r"\exists"}
ALT = ("Two trees. The left one is a chain of three boxes: for all x, there is y, x in y. The right one has the same "
       "three boxes, and each of the two quantifiers has one more child in colour: x in M below for all x, and y in M "
       "below there is y. Under the trees are the two formulas.")


@figure("f9-absm-relativization", size=(FULL * 0.95, 2.1), alt=ALT)
def relativization(c):
    w, h = 0.62, 0.24

    def box(x, y, tex, col="ink"):
        c.rounded_rect(x - w, y - h, x + w, y + h, 0.1, color=col, width=0.7,
                       fill=tint("accent", 0.9) if col == "accent" else None)
        c.label((x, y), tex, pos="center", size="footnotesize", color=col)

    def draw(f, x, y):
        if f[0] == "in":
            box(x, y, rf"{f[1]} \in {f[2]}")
            return
        box(x, y, f"{SIGN[f[0]]} {f[1]}")
        c.segment((x, y - h), (x if len(f) == 3 else x + 0.8, y - 1 + h), color="muted", width=0.6)
        if len(f) == 4:
            c.segment((x, y - h), (x - 0.8, y - 1 + h), color="accent", width=0.6)
            box(x - 0.8, y - 1, rf"{f[1]} \in M", "accent")
        draw(f[-1], x if len(f) == 3 else x + 0.8, y - 1)

    draw(PHI, 0, 0)
    draw(PHI_M, 5, 0)
    c.label((0, -2.75), r"\forall x\, \exists y\, (x \in y)", pos="center", size="footnotesize")
    c.label((5.6, -2.75), r"\forall x\, (x \in M \to \exists y\, (y \in M \wedge x \in y))", pos="center",
            size="footnotesize")
    c.arrow((1.3, -1), (2.7, -1), color="muted", width=0.7)
    c.label((2.0, -1), r"\varphi \mapsto \varphi^M", pos="above", size="scriptsize", color="muted")
