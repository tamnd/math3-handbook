"""F7, Chapter 7, fig:dept-elaboration. How Lean elaborates Vector.append v w before the kernel checks it.

The user writes Vector.append v w with v : Vector Nat 2 and w : Vector Nat 3. The elaborator puts metavariables for
the implicit arguments α, n, m, unifies the types of the explicit arguments with Vector ?α ?n and Vector ?α ?m, and
writes out the full term @Vector.append Nat 2 3 v w, which the kernel checks with the type Vector Nat (2 + 3).
The program solves the unification problems by matching and checks the solution and the final type.
"""

from mhb.figlib import FULL, figure

GIVEN = {"v": ("Nat", "2"), "w": ("Nat", "3")}
SOL = {}
for arg, (a, n) in zip(["v", "w"], [("?α", "?n"), ("?α", "?m")]):
    for meta, val in zip((a, n), GIVEN[arg]):
        assert SOL.setdefault(meta, val) == val
assert SOL == {"?α": "Nat", "?n": "2", "?m": "3"}
FULL_TERM = f"@Vector.append {SOL['?α']} {SOL['?n']} {SOL['?m']} v w"
assert FULL_TERM == "@Vector.append Nat 2 3 v w"
H = 1.62
ALT = ("Three boxes joined by arrows. Source: Vector.append v w, with v : Vector Nat 2 and w : Vector Nat 3. "
       "Elaborator: the metavariables ?alpha, ?n, ?m, the problems Vector ?alpha ?n =?= Vector Nat 2 and Vector ?alpha "
       "?m =?= Vector Nat 3, the solution ?alpha := Nat, ?n := 2, ?m := 3. Kernel: the term @Vector.append Nat 2 3 v w "
       "has the type Vector Nat (2 + 3).")


@figure("f7-dept-elaboration", size=(FULL, H), alt=ALT)
def elaboration(c):
    c.view(0, FULL, 0, H)
    boxes = [
        (0.02, 1.4, "source", "ink", [r"\mathtt{Vector.append\ v\ w}", r"v : \mathrm{Vector}\,\mathrm{Nat}\,2",
                                      r"w : \mathrm{Vector}\,\mathrm{Nat}\,3"]),
        (1.62, 3.72, "elaborator", "series1", [r"?\alpha,\ ?n,\ ?m",
                                               r"\mathrm{Vector}\,?\alpha\,?n =^? \mathrm{Vector}\,\mathrm{Nat}\,2",
                                               r"\mathrm{Vector}\,?\alpha\,?m =^? \mathrm{Vector}\,\mathrm{Nat}\,3",
                                               r"?\alpha := \mathrm{Nat},\ ?n := 2,\ ?m := 3"]),
        (3.94, FULL - 0.02, "kernel", "series3", [r"\mathtt{@Vector.append}", r"\mathtt{Nat\ 2\ 3\ v\ w}",
                                                  r": \mathrm{Vector}\,\mathrm{Nat}\,(2 + 3)"]),
    ]
    for x0, x1, head, col, lines in boxes:
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.05, color=col, width=0.6)
        c.text(((x0 + x1) / 2, H - 0.16), head, pos="center", size="scriptsize", color=col)
        y = H - 0.42
        for s in lines:
            c.label(((x0 + x1) / 2, y), s, pos="center", size="scriptsize")
            y -= 0.27
        assert y > -0.2
    for (_, a, *_), (b, *_) in zip(boxes, boxes[1:]):
        c.arrow((a + 0.02, H / 2), (b - 0.02, H / 2), color="muted", width=0.6)
