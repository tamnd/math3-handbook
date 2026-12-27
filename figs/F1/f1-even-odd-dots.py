"""F1, Chapter 3, fig:pf-even-odd. Even and odd numbers as dots in pairs, and the sum of two odd numbers.

(a) 6 is three pairs of dots, and 7 is three pairs with one dot left over. (b) 7 + 5: each odd number has one dot
left over, and the two spare dots make one more pair, so 12 is six pairs. The program checks the pair counts.
"""

from mhb.figlib import FULL, figure, tint


def pairs(n):
    return n // 2, n % 2


assert pairs(6) == (3, 0) and pairs(7) == (3, 1) and pairs(5) == (2, 1) and pairs(12) == (6, 0)

ALT = ("Two panels. (a) Six dots in two rows of three, labelled 6, even; below, seven dots: two rows of three and "
       "one dot on its own, labelled 7, odd. (b) Seven dots, two rows of three and one spare, next to five dots, two "
       "rows of two and one spare. The two spare dots are joined by a dashed line, and the label says 7 plus 5 "
       "equals 12, six pairs.")

D = 0.3
R = 0.085


def column(c, x0, y0, n, color="ink", fill=None):
    """n dots as pairs in columns, each column a pair: top row and bottom row; a spare dot at the end of the top row."""
    p, s = pairs(n)
    for k in range(p):
        for j in range(2):
            c.circle((x0 + D * k, y0 - D * j), R, color=color, width=0.6, fill=fill or tint(color, 0.6))
    if s:
        c.circle((x0 + D * p, y0), R, color="accent", width=0.8, fill="white")
    return x0 + D * p


@figure("f1-even-odd-dots", size=(FULL, 1.45), panels=2, alt=ALT)
def dots(a, b):
    column(a, 0, 0, 6)
    a.text((1.3, -0.15), "$6 = 3 + 3$, even", pos="right", size="footnotesize")
    column(a, 0, -0.9, 7)
    a.text((1.3, -1.05), "$7 = 3 + 3 + 1$, odd", pos="right", size="footnotesize")
    a.caption = "pairs, with one dot left or none"
    end7 = column(b, 0, 0, 7)
    column(b, 1.6, 0, 5)
    # the two spare dots: at (end7, 0) and at (1.6 + 2D, 0); join them with a curved band below
    x1, x2 = end7, 1.6 + 2 * D
    b.segment((x1, -0.12), (x1, -0.62), color="accent", width=0.7, dash="dashed")
    b.segment((x2, -0.12), (x2, -0.62), color="accent", width=0.7, dash="dashed")
    b.segment((x1, -0.62), (x2, -0.62), color="accent", width=0.7, dash="dashed")
    b.text(((x1 + x2) / 2, -0.82), "the two spare dots make a pair", pos="center", size="footnotesize",
           color="accent")
    b.text((1.2, -1.2), "$7 + 5 = 12$, six pairs", pos="center", size="footnotesize")
    b.caption = "odd plus odd is even"
