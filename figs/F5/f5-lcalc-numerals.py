"""F5, Chapter 5, fig:lcalc-numerals. The normal-order reduction of c_2 c_2 to c_4.

Each line is one term of the reduction, with the redex that the next step contracts underlined; the numbers on the
left count the steps. Bound variables get primes where two of them would have the same name, as the Go package prints
them. The program reduces the term with l_trace (f5kit, after examples/F5/lambda) and checks the 6 steps and the
result c_4 = c_{2^2}, as TestOpening of the Go package does, and the step counts of the arithmetic in the text.
"""

from f5kit import l_int, l_normalize, l_numeral, l_std, l_str, l_trace

from mhb.figlib import FULL, figure

TRACE = l_trace(l_std("c2 c2"), 100)
assert len(TRACE) == 7 and TRACE[-1][1] is None and l_int(TRACE[-1][0]) == 4
assert [p for _, p in TRACE[:-1]] == ["", "b", "bbf", "bb", "bbxxf", "bbxx"]
for src, n, steps in [("succ c2", 3, 3), ("add c2 c3", 5, 6), ("mult c2 c3", 6, 7), ("exp c2 c3", 8, 16)]:
    nf, k = l_normalize(l_std(src))
    assert l_int(nf) == n and k == steps, src
assert l_normalize(l_std("exp c2 c3"), applicative=True)[1] == 10
assert l_normalize(l_std("pred c3"))[1] == 36 and l_normalize(l_std("pred c3"), applicative=True)[1] == 43
assert l_str(l_numeral(2)) == "λf x. f (f x)"

ALT = ("Seven lines of lambda terms, numbered 0 to 6. Line 0 is the numeral two applied to itself, all underlined. "
       "Each later line is the result of contracting the underlined redex of the line before, and the redex moves "
       "inward under the binders lambda x x'. Line 6 is lambda x x'. x (x (x (x x'))), the numeral four.")


@figure("f5-lcalc-numerals", size=(FULL, 2.3), alt=ALT)
def numerals(c):
    c.view(-0.2, 10.0, -6.5, 0.4)
    for i, (t, p) in enumerate(TRACE):
        c.label((0.3, -i), str(i), pos="center", size="footnotesize", color="muted")
        c.label((0.8, -i), l_str(t, tex=True, mark=p), pos="right", size="footnotesize")
    c.label((9.8, -6), r"= c_4", pos="left", size="footnotesize", color="accent")
