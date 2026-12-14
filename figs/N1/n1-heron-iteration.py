"""N1, Chapter 3, fig:cpl-heron-iteration. Heron's iteration for the square root of 2.

(a) The terms x_1 = 2, x_2 = 3/2, x_3 = 17/12, x_4 = 577/408 of x_{n+1} = (x_n + 2/x_n)/2 (filled points) fall
toward the square root of 2 (dashed line), and the numbers 2/x_n (hollow points) rise toward it; the root lies
between them at each step. (b) The same steps as rectangles of area 2: sides x_n and 2/x_n. The next side is the
mean of the two sides, so each rectangle is closer to a square: 2 by 1, then 3/2 by 4/3, then 17/12 by 24/17. The
method: the program computes the terms with exact fractions and checks x_n^2 > 2, x_{n+1} < x_n and that each
rectangle has area 2.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

X = [Fraction(2)]
for _ in range(5):
    X.append((X[-1] + 2 / X[-1]) / 2)
assert X[:4] == [2, Fraction(3, 2), Fraction(17, 12), Fraction(577, 408)]
assert all(x * x > 2 for x in X) and all(y < x for x, y in zip(X, X[1:]))
assert all(x * (2 / x) == 2 for x in X)
R2 = 2 ** 0.5
SX = 0.45   # one step of n is 0.45 units, so that both panels use one scale

ALT = ("Two panels. On the left, filled points over n = 1 to 5 fall from 2 toward a dashed line at the square root "
       "of 2, while hollow points rise from 1 toward the same line. On the right, three rectangles share the lower "
       "left corner: a wide flat one of 2 by 1, then 3/2 by 4/3, then 17/12 by 24/17, which looks almost square.")


@figure("n1-heron-iteration", size=(FULL, 2.2), panels=2, aspect="equal", share=False, alt=ALT)
def heron(p, q):
    p.axes(0, 5.5 * SX, 0.9, 2.1, xlabel="n", ylabel="", xticks=[n * SX for n in range(1, 6)],
           xticklabels=[str(n) for n in range(1, 6)], yticks=[1, 1.5, 2], origin=(0, 0.9), zero="")
    p.segment((0, R2), (5.5 * SX, R2), color="muted", width=style.CTRL, dash="dashed")
    p.label((5.5 * SX, R2), "\\sqrt{2}", pos="right", color="muted", size="footnotesize", gap=2)
    for n in range(1, 6):
        p.point((n * SX, float(X[n - 1])), r=1.6, color="accent")
        p.point((n * SX, float(2 / X[n - 1])), r=1.6, color="ink", hollow=True)
    p.label((SX, 2), "x_n", pos="right", color="accent", size="footnotesize", gap=4)
    p.label((SX, 1), "2/x_n", pos="right", size="footnotesize", gap=4)
    p.caption = "$x_n$ and $2/x_n$"
    for k, (col, dash) in enumerate((("muted", "solid"), ("ink", "solid"), ("accent", "solid"))):
        w, h = float(X[k]), float(2 / X[k])
        q.path([(0, 0), (w, 0), (w, h), (0, h)], color=col, width=style.CTRL, dash=dash, closed=True)
    q.label((2, 0.5), "2 \\times 1", pos="right", color="muted", size="footnotesize", gap=2)
    q.label((1.5, 4 / 3), "\\tfrac32 \\times \\tfrac43", pos="right", size="footnotesize", gap=2)
    q.label((0.7, 24 / 17), "\\tfrac{17}{12} \\times \\tfrac{24}{17}", pos="above", color="accent",
            size="footnotesize", gap=2)
    q.caption = "rectangles of area 2"
