"""F7, Chapter 7, fig:dept-conversion. The conversion check of ExampleChecker_conversion in examples/F7/dept.

The term cons zero zero nil is checked against Vec ((λm. succ m : Nat → Nat) zero). The checker infers the type
Vec (succ zero) for the term, normalizes the expected type, and compares the two normal forms up to the names of
bound variables. The program computes the normal form of the index with the evaluator of f7dept and checks that it
is succ zero, the index of the inferred type.
"""

from f7dept import app, evaluate, lam, quote, show, var

from mhb.figlib import FULL, figure

INDEX = app(lam("m", app(var("succ"), var("m"))), var("zero"))
NF = show(quote({"succ", "zero"}, evaluate({}, INDEX)))
assert NF == "succ zero", NF
H = 1.55
ALT = ("Left: the expected type Vec ((lambda m dot succ m : Nat to Nat) zero) with an arrow down marked normalize, beta, "
       "to Vec (succ zero). Right: the term cons zero zero nil with an arrow down marked infer to Vec (succ zero). "
       "Between the two results the sign of conversion, with the words: equal up to bound names.")


@figure("f7-dept-conversion", size=(FULL, H), alt=ALT)
def conversion(c):
    c.view(0, FULL, 0, H)
    xl, xr, yt, yb = 1.35, 3.95, H - 0.2, 0.32
    c.text((xl, yt + 0.02), "expected type", pos="center", size="scriptsize", color="muted")
    c.label((xl, yt - 0.22), r"\mathrm{Vec}\,((\lambda m.\,\mathrm{succ}\,m : \mathrm{Nat} \to \mathrm{Nat})\,"
            r"\mathrm{zero})", pos="center", size="scriptsize", color="series1")
    c.text((xr, yt + 0.02), "term", pos="center", size="scriptsize", color="muted")
    c.label((xr, yt - 0.22), r"\mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil}", pos="center", size="scriptsize",
            color="series2")
    for x, word, col in [(xl, r"\text{normalize } (\beta)", "series1"), (xr, r"\text{infer}", "series2")]:
        c.arrow((x, yt - 0.36), (x, yb + 0.15), color=col, width=0.6)
        c.label((x + 0.06, (yt + yb) / 2 - 0.12), word, pos="right", size="scriptsize", color=col, gap=0)
        c.label((x, yb), r"\mathrm{Vec}\,(" + NF.replace("succ", r"\mathrm{succ}\,").replace("zero", r"\mathrm{zero}")
                + ")", pos="center", size="scriptsize")
    c.label(((xl + xr) / 2, yb), r"\equiv", pos="center", size="small")
    c.text(((xl + xr) / 2, yb - 0.22), "equal up to bound names", pos="center", size="scriptsize", color="muted")
