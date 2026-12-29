"""F11, Chapter 1, fig:mltt-judgements. The four forms of judgement, each with one example.

Four boxes stand in a row. The top line of a box is the form of the judgement, the bottom line an example. The program
checks the examples by computation: the exchange applied twice gives back each element of 2, the exchange is one of the
four functions from 2 to 2, and the exchange of each element is again an element of 2.
"""

from itertools import product

from mhb.figlib import FULL, figure

H = 1.25
W = FULL / 4                         # the width of a box with its margin
EXCH = {0: 1, 1: 0}
assert EXCH[EXCH[0]] == 0            # exch(exch(0)) computes to 0
assert all(EXCH[EXCH[x]] == x for x in (0, 1))
FUNCTIONS = list(product(range(2), repeat=2))   # a function on 2 is its pair of values
assert len(FUNCTIONS) == 4 and tuple(EXCH[x] for x in (0, 1)) in FUNCTIONS
assert all(EXCH[x] in (0, 1) for x in (0, 1))   # exch(x) is an element of 2 for each x
FORMS = (r"\Gamma \vdash A \ \mathsf{type}", r"\Gamma \vdash A \equiv B \ \mathsf{type}", r"\Gamma \vdash a : A",
         r"\Gamma \vdash a \equiv b : A")
EXAMPLES = (r"\vdash \mathbf{2} \ \mathsf{type}", r"\vdash \mathbf{2} \to \mathbf{2} \equiv \textstyle\prod_{x : \mathbf{2}} \mathbf{2} \ \mathsf{type}",
            r"x : \mathbf{2} \vdash \mathrm{exch}(x) : \mathbf{2}",
            r"\vdash \mathrm{exch}(\mathrm{exch}(0_{\mathbf{2}})) \equiv 0_{\mathbf{2}} : \mathbf{2}")
NAMES = ("a type", "the same type", "an element", "the same element")
ALT = ("Four boxes in a row. The first has the form Gamma entails A type, with the example 2 type. The second has the "
       "form A equivalent to B type, with the example 2 to 2 equivalent to the product over x in 2 of 2. The third has "
       "the form a of type A, with the example exch of x of type 2 in the context x of type 2. The fourth has the form "
       "a equivalent to b of type A, with the example exch of exch of 0 equivalent to 0.")


@figure("f11-mltt-judgements", size=(FULL, H), alt=ALT)
def judgements_figure(c):
    c.view(0, FULL, 0, H)
    for k in range(4):
        x0, x1 = k * W + 0.025, (k + 1) * W - 0.025
        c.rounded_rect(x0, 0.08, x1, H - 0.08, 0.08, color="series1", width=0.6)
        xm = (x0 + x1) / 2
        c.text((xm, H - 0.26), NAMES[k], size="footnotesize", color="series1")
        c.label((xm, 0.74), FORMS[k], pos="center", size="footnotesize")
        c.label((xm, 0.32), EXAMPLES[k], pos="center", size="scriptsize")
