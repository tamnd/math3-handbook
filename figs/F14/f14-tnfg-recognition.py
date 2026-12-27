"""F14, Chapter 10, fig:tnfg-recognition. The structure on the category and the structure on H = End(omega)."""

from mhb.figlib import FULL, figure, style

ROWS = (
    (r"\mathcal{C} \text{ abelian, } \omega \text{ exact and faithful}", r"\text{algebra } H"),
    (r"X \otimes Y", r"\Delta \colon H \to H \otimes H"),
    (r"\text{unit } I", r"\varepsilon \colon H \to K"),
    (r"\text{left duals } X^*", r"S \colon H \to H"),
    (r"\text{symmetry, respected by } \omega", r"\Delta = \tau \Delta"),
)
ALT = ("A table with two columns, C with omega on the left and H = End(omega) on the right, and an arrow with two heads in "
       "each row. C abelian with omega exact and faithful belongs to the algebra H. The tensor product X tensor Y belongs "
       "to the coproduct Delta from H to H tensor H. The unit I belongs to the counit epsilon from H to K. The left duals "
       "X star belong to the antipode S from H to H. A symmetry that omega respects belongs to Delta = tau Delta.")


@figure("f14-tnfg-recognition", size=(FULL, 2.0), alt=ALT)
def recognition(a):
    h, left, right = 0.62, 0.0, 6.4
    a.label((left, 0.75), r"\mathcal{C}, \; \omega", pos="center", size="small", color="accent")
    a.label((right, 0.75), r"H = \operatorname{End}(\omega)", pos="center", size="small", color="accent")
    a.path([(-2.5, 0.38), (8.2, 0.38)], color="ink", width=style.CONSTR)
    for i, (c, s) in enumerate(ROWS):
        y = -h * i
        a.label((left, y), c, pos="center", size="small")
        a.label((right, y), s, pos="center", size="small")
        a.path([(2.9, y), (4.3, y)], color="accent", width=style.VECTOR, arrow="<->")
