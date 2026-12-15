"""S4, Chapter 10, fig:kgl-add-bar. Ben's bag holds 1 kg 600 g of potatoes, and he adds 800 g of onions. A bar model:
a part of 1600 g and a part of 800 g, with "?" over the whole. Under the bar, the whole is cut again at each 1000 g:
1000 g, 1000 g and 400 g, so the whole is 2 kg 400 g.

Method: the parts are in grams; the total 1600 + 800 = 2400 comes from the code, and divmod(2400, 1000) = (2, 400)
gives the second cut.
"""

from mhb.figlib import WIDE, figure
from mhb.figlib.school import bar, kid

A, B = 1600, 800
T = A + B
KG, G = divmod(T, 1000)
assert (T, KG, G) == (2400, 2, 400)
U = 0.0017


@figure("s4-kgl-add-bar", size=(WIDE, 1.8), alt="A bar model. The top bar has a part of 1 kg 600 g and a part of 800 g, and a question mark for the whole. The bar under it is cut into 1000 g, 1000 g and 400 g.")
def add_bar(c):
    kid(c, "normalsize")
    bar(c, [A, B], ["1\\ \\text{kg}\\ 600\\ \\text{g}", "800\\ \\text{g}"], unit=U, h=0.6, total="?")
    bar(c, [1000] * KG + [G], ["1000\\ \\text{g}"] * KG + ["400\\ \\text{g}"], at=(0, -0.95), unit=U, h=0.6,
        fills=["white"] * KG + ["white"])
    for x in (A * U,):
        c.segment((x, 0.0), (x, -0.35), color="muted", width=0.5, dash="dashed")
