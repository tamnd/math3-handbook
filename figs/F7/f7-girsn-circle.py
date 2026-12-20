"""F7, Chapter 6, fig:girsn-circle. The circle in Tait's clause for the type ∀X.A.

Left, the clause for an arrow type: the set of A → B is defined from the sets of A and of B, two smaller types.
Right, the clause eq:girsn-tait-forall for ∀X.X → X: the set would be defined from the sets of all instances B → B.
The program forms the instances by substitution in the body X → X, and checks that the instance at B = ∀X.X → X
contains the type being defined, so its arrow goes back up.
"""

from mhb.figlib import FULL, figure

BODY = "X → X"
TOP = "∀X." + BODY


def instance(b):
    p = f"({b})" if " " in b else b
    return BODY.replace("X", p)


INSTANCES = [instance(b) for b in ("Y", "Y → Y", TOP)]
assert INSTANCES[0] == "Y → Y" and INSTANCES[1] == "(Y → Y) → (Y → Y)"
assert TOP in INSTANCES[2] and len(INSTANCES[2]) > len(TOP)


def tex(s):
    for a, b in (("∀", r"\forall "), ("→", r"\to ")):
        s = s.replace(a, b)
    return r"\mathrm{Red}_{" + s + "}"


H = 1.75
ALT = ("Two panels. Left, Red of A to B at the top, with arrows down to Red of A and Red of B. Right, Red of for all "
       "X, X to X at the top, with arrows down to the sets of three instances: Y to Y, (Y to Y) to (Y to Y), and "
       "(for all X, X to X) to (for all X, X to X). From the third instance, a marked arrow goes back up to the top, "
       "since the instance contains the type being defined.")


@figure("f7-girsn-circle", size=(FULL, H), alt=ALT)
def circle(c):
    c.view(0, FULL, 0, H)
    top, low = H - 0.2, 0.3
    xl = 0.85
    c.label((xl, top), tex("A → B"), pos="center", size="footnotesize")
    for dx, s in ((-0.45, "A"), (0.45, "B")):
        c.arrow((xl + dx * 0.3, top - 0.15), (xl + dx, low + 0.17), width=0.6)
        c.label((xl + dx, low), tex(s), pos="center", size="footnotesize")
    c.text((xl, 0.03), "smaller types", pos="center", size="scriptsize", color="muted")
    xr = 3.2
    c.label((xr, top), tex(TOP), pos="center", size="footnotesize")
    xs = [xr - 1.15, xr - 0.05, xr + 1.15]
    for i, (x, s) in enumerate(zip(xs, INSTANCES)):
        back = i == 2
        c.arrow((xr + (x - xr) * 0.2, top - 0.15), (x, low + 0.17), width=0.6)
        c.label((x, low), tex(s), pos="center", size="scriptsize", color="series1" if back else "ink")
    xb = FULL - 0.08
    c.path([(xs[2] + 0.72, low), (xb, low), (xb, top), (xr + 0.55, top)], color="series1", width=0.8, arrow="->")
    c.text((xb - 0.05, (low + top) / 2), "back", pos="left", size="scriptsize", color="series1")
