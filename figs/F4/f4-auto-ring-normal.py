"""F4, Chapter 7, fig:auto-ring-normal. Two expressions with the same normal form a^2 + 2ab + b^2.

Left column: (a + b)^2. Right column: (a - b)^2 + 4ab. Each column multiplies out the products, writes each monomial
with its variables in the order a, b, and adds the coefficients of equal monomials. The two columns end in the same
sorted sum, so ring proves (a + b)^2 = (a - b)^2 + 4 * a * b.
"""

from mhb.figlib import FULL, figure, tint

LEFT = [r"(a+b)^2", r"(a+b)(a+b)", r"aa + ab + ba + bb", r"a^2 + ab + ab + b^2"]
RIGHT = [r"(a-b)^2 + 4ab", r"(a-b)(a-b) + 4ab", r"aa - ab - ba + bb + 4ab", r"a^2 - ab - ab + b^2 + 4ab"]
STEPS = ["write the power", "distribute", "sort the variables"]
END = r"a^2 + 2ab + b^2"

ALT = ("Two columns of expressions with arrows down. Left: (a + b) squared, then (a + b)(a + b), then aa + ab + ba + bb, "
       "then a squared + ab + ab + b squared. Right: (a - b) squared + 4ab, then (a - b)(a - b) + 4ab, then "
       "aa - ab - ba + bb + 4ab, then a squared - ab - ab + b squared + 4ab. The steps are labelled write the power, "
       "distribute, and sort the variables. Both columns end with an arrow labelled add equal monomials into one "
       "box: a squared + 2ab + b squared.")


@figure("f4-auto-ring-normal", size=(FULL, 2.5), alt=ALT)
def normal(c):
    xl, xr, dy, y0 = 1.3, 4.0, 0.42, 2.3
    for k in range(4):
        y = y0 - k * dy
        c.label((xl, y), LEFT[k], pos="center", size="small")
        c.label((xr, y), RIGHT[k], pos="center", size="small")
        if k < 3:
            c.arrow((xl, y - 0.11), (xl, y - dy + 0.11), width=0.5)
            c.arrow((xr, y - 0.11), (xr, y - dy + 0.11), width=0.5)
            c.text(((xl + xr) / 2, y - dy / 2), STEPS[k], size="scriptsize", color="muted")
    yb = y0 - 3 * dy
    ye = 0.22
    c.rounded_rect((xl + xr) / 2 - 0.75, ye - 0.15, (xl + xr) / 2 + 0.75, ye + 0.15, 0.05, color="accent",
                   width=0.6, fill=tint("accent", 0.88))
    c.label(((xl + xr) / 2, ye), END, pos="center", size="small", color="accent")
    c.arrow((xl, yb - 0.12), ((xl + xr) / 2 - 0.5, ye + 0.16), width=0.5)
    c.arrow((xr, yb - 0.12), ((xl + xr) / 2 + 0.5, ye + 0.16), width=0.5)
    c.text(((xl + xr) / 2, yb - 0.2), "add equal monomials", size="scriptsize", color="muted")
