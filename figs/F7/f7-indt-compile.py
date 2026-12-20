"""F7, Chapter 8, fig:indt-compile. A definition by matching, and the recursor term that Lean makes from it.

PRINT is what Lean prints with #print for double and double._f (Section 8.7). The program checks that the
recursive call double n of the definition is the only call, and that it becomes x.1 in double._f. It then computes
the table Nat.below 3 as brecOn fills it, (double 2, (double 1, (double 0, ()))), and checks that x.1 + 2 gives
double 3.
"""

from f7indt import tex

from mhb.figlib import FULL, figure

DEF = ["def double : Nat → Nat", "| 0 => 0", "| n + 1 => double n + 2"]
PRINT = ["double := fun x => Nat.brecOn x double._f", "double._f := fun x f => match x with",
         "| 0 => fun x => 0", "| n + 1 => fun x => x.1 + 2"]
assert sum(ln.count("double n") for ln in DEF) == 1 and "x.1" in PRINT[3] and "double n" not in " ".join(PRINT)
assert DEF[2].replace("double n", "x.1").endswith(PRINT[3].split("=> ")[-1])


def double(n):
    return 0 if n == 0 else double(n - 1) + 2


def below(n):
    """The table Nat.below n: the values at n - 1, n - 2, ..., 0, as nested pairs ending in ()."""
    t = ()
    for k in range(n):
        t = (double(k), t)
    return t


def show(t):
    return "()" if t == () else f"({t[0]}, {show(t[1])})"


TABLE = below(3)
assert show(TABLE) == "(4, (2, (0, ())))" and TABLE[0] + 2 == double(3) == 6


def code(s):
    return tex(s).replace(r"\mathrm{double._f}", r"\mathrm{double.\_f}").replace(r"\mathrm{x.1}", "x.1")


H = 1.65
ALT = ("Left, a box with the definition of double by matching: double of 0 is 0, and double of n + 1 is double n "
       "+ 2. Right, a box with what Lean makes: double is fun x, Nat.brecOn x double._f, and double._f matches x, "
       "with the value 0 at 0 and x.1 + 2 at n + 1. An arrow joins the call double n on the left to x.1 on the "
       "right. Below, the table x : Nat.below 3 is (double 2, (double 1, (double 0, ()))), which is (4, (2, (0, "
       "()))), so double 3 = x.1 + 2 = 6.")


@figure("f7-indt-compile", size=(FULL, H), alt=ALT)
def compile_fig(c):
    c.view(0, FULL, 0, H)
    top, dy = H - 0.2, 0.22
    lx0, lx1 = 0.05, 1.75
    c.rounded_rect(lx0, top - 2 * dy - 0.15, lx1, top + 0.13, 0.05, color="muted", width=0.5)
    for i, ln in enumerate(DEF):
        col = "series2" if "double n" in ln else "ink"
        c.label((lx0 + 0.08, top - i * dy), code(ln), pos="right", gap=0, size="footnotesize", color=col)
    rx0, rx1 = 2.2, FULL - 0.02
    c.rounded_rect(rx0, top - 3 * dy - 0.15, rx1, top + 0.13, 0.05, color="muted", width=0.5)
    for i, ln in enumerate(PRINT):
        col = "series2" if "x.1" in ln else "ink"
        c.label((rx0 + 0.08, top - i * dy), code(ln), pos="right", gap=0, size="footnotesize", color=col)
    c.arrow((lx1 + 0.03, top - 2 * dy), (rx0 - 0.03, top - 3 * dy), width=0.6, color="series2")
    c.text(((lx1 + rx0) / 2, top - 2.5 * dy + 0.02), "Lean", pos="above", size="scriptsize", color="series2")
    yt = 0.4
    row = (r"x : \mathrm{Nat.below}\,3 = (\mathrm{double}\,2, (\mathrm{double}\,1, (\mathrm{double}\,0, ()))) = "
           + show(TABLE))
    c.label((lx0 + 0.08, yt), row, pos="right", gap=0, size="footnotesize", color="series1")
    c.label((lx0 + 0.08, yt - 0.25), rf"\mathrm{{double}}\,3 = x.1 + 2 = {TABLE[0]} + 2 = {double(3)}", pos="right",
            gap=0, size="footnotesize", color="series1")
