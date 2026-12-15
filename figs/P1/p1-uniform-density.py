"""P1, Chapter 6, fig:cl-uniform. The uniform law on [1, 4].

Panel (a): the density 1/3 on [1, 4], with the area over [2, 3] shaded; the area is (3 - 2)/3 = 1/3. Panel (b): the
distribution function, 0 before 1, (x - 1)/3 on [1, 4] and 1 after 4; the rise over [2, 3] is the same 1/3. The program
checks the area and the rise.
"""

from mhb.figlib import FULL, figure, style

A, B, C, D = 1.0, 4.0, 2.0, 3.0
H = 1 / (B - A)


def F(x):
    return min(1.0, max(0.0, (x - A) / (B - A)))


assert abs((D - C) * H - 1 / 3) < 1e-12 and abs(F(D) - F(C) - 1 / 3) < 1e-12

ALT = ("Two panels. (a) A flat density of height one third over 1 to 4, with the strip over 2 to 3 shaded. (b) A "
       "distribution function that is 0 up to 1, rises in a straight line to 1 at 4, and stays at 1; the rise over "
       "2 to 3 is marked.")

Y = 3.0   # the vertical scale of panel (a), so that the height 1/3 is visible


@figure("p1-uniform-density", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def uniform(a, b):
    a.region([(C, 0), (C, H * Y), (D, H * Y), (D, 0)], k=0.55)
    a.polyline([(0, 0), (A, 0)], color="accent", width=style.CURVE)
    a.polyline([(A, H * Y), (B, H * Y)], color="accent", width=style.CURVE)
    a.polyline([(B, 0), (5, 0)], color="accent", width=style.CURVE)
    a.segment((A, 0), (A, H * Y), color="muted", width=style.CONSTR, dash="dashed")
    a.segment((B, 0), (B, H * Y), color="muted", width=style.CONSTR, dash="dashed")
    a.label(((C + D) / 2, H * Y / 2), r"\tfrac13", pos="center", size="footnotesize")
    a.axes(0, 5, 0, 1.4, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[H * Y], yticklabels=[r"\tfrac13"],
           zero="")
    a.caption = r"the density $f(x)$"
    b.function(F, 0, 5, n=500, color="accent", width=style.CURVE)
    b.segment((C, F(C)), (D, F(C)), color="muted", width=style.CONSTR, dash="dashed")
    b.segment((D, F(C)), (D, F(D)), color="ink", width=style.VECTOR)
    b.label((D, (F(C) + F(D)) / 2), r"\tfrac13", pos="right", size="footnotesize")
    b.axes(0, 5, 0, 1.1, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[1], zero="")
    b.caption = r"the distribution function $F(x)$"
