"""F5, Chapter 5, fig:lcalc-opening. The four models of computation of the volume and the simulations between them.

Register programs and Turing machines at the top, partial recursive functions and the λ-calculus at the bottom. An
arrow from one model to another means that every partial function computed in the first is computed in the second.
The two arrows of this chapter join the partial recursive functions and the λ-calculus: a term for each function
(prop:lcalc-recursive-definable) and a search for the normal form (thm:lcalc-equivalence). The program checks one
turn of the new arrows on small inputs (f5kit, after examples/F5/lambda): the terms for addition, multiplication and
the predecessor reduce numerals to the numerals of the values, and normal order finds them.
"""

from f5kit import l_app, l_int, l_normalize, l_numeral, l_std

from mhb.figlib import FULL, figure

for m in range(4):
    for n in range(4):
        assert l_int(l_normalize(l_app(l_std("add"), l_numeral(m), l_numeral(n)))[0]) == m + n
        assert l_int(l_normalize(l_app(l_std("mult"), l_numeral(m), l_numeral(n)))[0]) == m * n
    assert l_int(l_normalize(l_app(l_std("pred"), l_numeral(m)))[0]) == max(m - 1, 0)

ALT = ("Four rounded boxes in a square: register programs at the top left, Turing machines at the top right, partial "
       "recursive functions at the bottom left and the lambda calculus at the bottom right. Arrows in both "
       "directions join the boxes at the top, on the left and at the bottom, but not on the right: the two "
       "simulations of Chapter 2 at the top, the compiler and the normal form of Chapter 4 on the left, and at the "
       "bottom the two results of this chapter, a term for each function and a search for the normal form.")


@figure("f5-lcalc-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    c.view(-0.3, 6.3, -2.45, 0.6)
    B = {"reg": (0.0, 0.0, 2.1, 0.45, "register programs"), "tm": (4.2, 0.0, 6.0, 0.45, "Turing machines"),
         "rec": (0.0, -2.2, 2.1, -1.75, "partial recursive functions"), "lam": (4.2, -2.2, 6.0, -1.75, "λ-calculus")}
    for key, (x0, y0, x1, y1, words) in B.items():
        c.rounded_rect(x0, y0, x1, y1, 0.1, color="accent", width=0.6 if key != "lam" else 0.9)
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), words, pos="center", size="small")
    c.arrow((2.15, 0.3), (4.15, 0.3), width=0.6)
    c.text((3.15, 0.32), "Chapter 2: the registers on a tape", pos="above", size="scriptsize", color="muted")
    c.arrow((4.15, 0.15), (2.15, 0.15), width=0.6)
    c.text((3.15, 0.13), "Chapter 2: the tape in registers", pos="below", size="scriptsize", color="muted")
    c.arrow((0.6, -1.7), (0.6, -0.05), width=0.6)
    c.text((0.55, -0.9), "compiler", pos="left", size="scriptsize", color="muted")
    c.arrow((1.2, -0.05), (1.2, -1.7), width=0.6)
    c.text((1.25, -0.9), "normal form", pos="right", size="scriptsize", color="muted")
    c.arrow((2.15, -1.9), (4.15, -1.9), width=0.8, color="accent")
    c.text((3.15, -1.88), "a term for each function", pos="above", size="footnotesize", color="accent")
    c.arrow((4.15, -2.05), (2.15, -2.05), width=0.8, color="accent")
    c.text((3.15, -2.07), "a search for the normal form", pos="below", size="footnotesize", color="accent")
