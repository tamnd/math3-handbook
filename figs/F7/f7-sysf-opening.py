"""F7, Chapter 5, fig:sysf-opening. One polymorphic identity used at three types.

OUT is what `sysf -check` prints for "id [Nat]", "id [Bool]" and "id [∀X.X → X] id" (examples/F7/sysf). The figure
reads the type of id and of each instance from the derivations, and draws id in the middle with an arrow to each
instance. The third instance takes id itself as its argument and gives the type of id back.
"""

from mhb.figlib import FULL, figure

OUT = """\
(∀E) ⊢ id [Nat] : Nat → Nat
  (def) ⊢ id : ∀X.X → X
(∀E) ⊢ id [Bool] : Bool → Bool
  (def) ⊢ id : ∀X.X → X
(→E) ⊢ id [∀X.X → X] id : ∀X.X → X
  (∀E) ⊢ id [∀X.X → X] : (∀X.X → X) → ∀X.X → X
    (def) ⊢ id : ∀X.X → X
  (def) ⊢ id : ∀X.X → X
"""
LINES = OUT.splitlines()


def judgement(ln):
    term, ty = ln.split("⊢ ", 1)[1].rsplit(" : ", 1)
    return term, ty


assert all(judgement(ln) == ("id", "∀X.X → X") for ln in LINES if "(def)" in ln)
assert judgement(LINES[0]) == ("id [Nat]", "Nat → Nat")
assert judgement(LINES[2]) == ("id [Bool]", "Bool → Bool")
assert judgement(LINES[5]) == ("id [∀X.X → X]", "(∀X.X → X) → ∀X.X → X")
assert judgement(LINES[4]) == ("id [∀X.X → X] id", "∀X.X → X")


def tex(s):
    """A type or term of the printout in LaTeX, without Unicode Greek inside the math."""
    for a, b in (("∀", r"\forall "), ("→", r"\to "), ("Nat", r"\mathrm{Nat}"), ("Bool", r"\mathrm{Bool}"),
                 ("id", r"\mathrm{id}"), (" [", r"\,[")):
        s = s.replace(a, b)
    return s


ROWS = [(tex("id [Nat]"), tex("Nat → Nat")), (tex("id [Bool]"), tex("Bool → Bool")),
        (tex("id [∀X.X → X]"), tex("(∀X.X → X) → ∀X.X → X"))]

H = 2.15
ALT = ("Left, a box with the term id equal to capital lambda X dot lambda x of type X dot x, of the type for all X, "
       "X to X. Three arrows go to the right, each marked with a type. The first gives id at Nat, of the type Nat "
       "to Nat; the second gives id at Bool, of the type Bool to Bool; the third gives id at for all X, X to X, of "
       "the type (for all X, X to X) to for all X, X to X, and applied to id itself it gives back the type of id.")


@figure("f7-sysf-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    x0, x1 = 0.05, 1.85
    ym = H / 2
    c.rounded_rect(x0, ym - 0.38, x1, ym + 0.38, 0.06, color="ink", width=0.6)
    c.label(((x0 + x1) / 2, ym + 0.13), r"\mathrm{id} = \Lambda X.\lambda x{:}X.x", pos="center")
    c.label(((x0 + x1) / 2, ym - 0.17), r":\forall X.X \to X", pos="center", color="series1")
    xr = 2.75
    ys = [H - 0.25, ym + 0.1, 0.55]
    for (term, ty), y, col in zip(ROWS, ys, ("series2", "series3", "series1")):
        c.arrow((x1 + 0.05, ym + (y - ym) * 0.25), (xr - 0.1, y), width=0.6)
        c.label((xr, y + 0.1), term, pos="right", gap=0)
        c.label((xr, y - 0.15), ":" + ty, pos="right", color=col, size="footnotesize", gap=0)
    c.label((xr, ys[2] - 0.4), "applied to $\\mathrm{id}$: $" + tex("∀X.X → X") + "$", pos="right", color="series1",
            size="footnotesize", gap=0, math=False)
