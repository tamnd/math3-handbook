"""F5, Chapter 3, fig:prec-schema. Primitive recursion as a loop that counts y up from 0.

The values h(x, 0), h(x, 1), ..., h(x, y) of h = Rec(f, g) form a chain: the first is f(x), and g turns h(x, i) into
h(x, i + 1), with x and i as further arguments. The numbers are those of mult(3, y), with f = zero and g(x, y, z) =
add(z, x), so the chain is 0, 3, 6, 9, 12. The program evaluates the term of mult (f5kit, after examples/F5/prec) and
checks the chain.
"""

from f5kit import P_MULT, box, p_eval

from mhb.figlib import FULL, figure

CHAIN = [p_eval(P_MULT, 3, y) for y in range(5)]
assert CHAIN == [0, 3, 6, 9, 12]

ALT = ("A chain of six boxes from left to right: from the box x = 3 an arrow labelled f leads to h(x, 0) = 0, then "
       "arrows labelled g(x, 0, .), g(x, 1, .), g(x, 2, .), g(x, 3, .) lead to h(x, 1) = 3, h(x, 2) = 6, h(x, 3) = 9 "
       "and h(x, 4) = 12, for x = 3 and h = mult.")


@figure("f5-prec-schema", size=(FULL, 1.5), alt=ALT)
def schema(c):
    c.view(-0.8, 6.5, -0.65, 0.6)
    w, gap = 0.8, 0.55
    box(c, -0.75, -0.2, -0.15, 0.2, r"x = 3", math=True, size="footnotesize")
    for y, v in enumerate(CHAIN):
        x0 = 0.25 + y * (w + gap)
        box(c, x0, -0.25, x0 + w, 0.25, rf"h(3, {y}) = {v}", accent=(y == 4), math=True, size="footnotesize")
        if y == 0:
            c.arrow((-0.15, 0), (x0, 0))
            c.label((x0 - 0.2, 0.05), r"f", pos="above", size="footnotesize")
        else:
            c.arrow((x0 - gap, 0), (x0, 0))
            c.label((x0 - gap / 2, 0.2), rf"g(x, {y - 1}, \cdot)", pos="above", size="scriptsize")
    c.label((3.3, -0.5), r"h(x, 0) = f(x), \quad h(x, y + 1) = g(x, y, h(x, y)); \quad "
            r"\text{here } f = \operatorname{zero},\ g(x, y, z) = \operatorname{add}(z, x)", pos="center",
            size="footnotesize")
