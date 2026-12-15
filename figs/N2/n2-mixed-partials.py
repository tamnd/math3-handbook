"""N2, Chapter 6, fig:hder-mixed-partials.

The rectangle with the corners (a, b), (a + h, b), (a, b + k) and (a + h, b + k). The double difference
S(h, k) = f(a + h, b + k) - f(a + h, b) - f(a, b + k) + f(a, b) takes the corners with the signs +, -, -, +.

The method: the program checks for f(x, y) = x y + x^3 + sin y that S(h, k) = h k, since the terms in x alone and in
y alone cancel, and that the grouping by columns and the grouping by rows give the same number.
"""

import math

from mhb.figlib import figure


def f(x, y):
    return x * y + x ** 3 + math.sin(y)


A, B, H, K = 0.3, -0.2, 0.7, 0.4
S = f(A + H, B + K) - f(A + H, B) - f(A, B + K) + f(A, B)
g = lambda x: f(x, B + K) - f(x, B)
q = lambda y: f(A + H, y) - f(A, y)
assert abs(S - H * K) < 1e-12
assert abs((g(A + H) - g(A)) - (q(B + K) - q(B))) < 1e-12

ALT = ("A rectangle with a dot at each corner. The lower left corner is (a, b) and the upper right corner is "
       "(a + h, b + k); both carry a plus sign. The other two corners, (a + h, b) and (a, b + k), carry a minus "
       "sign. A brace under the rectangle marks its width h and a brace at its right side marks its height k.")


@figure("n2-mixed-partials", size=(2.9, 2.0), alt=ALT)
def mixed_partials(c):
    w, t = 2.4, 1.4
    c.view(-0.9, 3.3, -0.7, 2.0)
    c.polygon([(0, 0), (w, 0), (w, t), (0, t)], color="muted", width=0.6)
    corners = [((0, 0), "+", "(a, b)", "below left"), ((w, 0), "-", "(a + h, b)", "below right"),
               ((0, t), "-", "(a, b + k)", "above left"), ((w, t), "+", "(a + h, b + k)", "above right")]
    for p, sign, name, pos in corners:
        c.point(p, color="accent" if sign == "+" else "ink")
        c.label(p, name, pos=pos, size="footnotesize")
        inner = {"below left": "above right", "below right": "above left", "above left": "below right",
                 "above right": "below left"}[pos]
        c.label(p, sign, pos=inner, color="accent" if sign == "+" else "ink")
    c.brace((w, -0.32), (0, -0.32), "h", size="footnotesize")
    c.brace((w + 0.32, t), (w + 0.32, 0), "k", size="footnotesize")
