"""F12, Chapter 6, fig:arab-first-figure. The first figure of al-Khwarizmi for x^2 + 10x = 39 (Rosen 1831, pp. 13-15):
the square x^2 in the middle, a rectangle of breadth 10/4 on each of its four sides, and four corner squares of side
10/4 that complete a square of side x + 5. The program checks 39 + 25 = 64 = 8^2 and x = 3, and draws the areas in
place of Rosen's letters."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

B, C = 10.0, 39.0
Q = B / 4
X = math.sqrt(C + 4 * Q * Q) - 2 * Q
assert math.isclose(4 * Q * Q, 25.0) and math.isclose(C + 4 * Q * Q, 64.0) and math.isclose(X, 3.0)
assert math.isclose(X * X + 4 * Q * X, C)
S = X + 2 * Q
assert math.isclose(S, 8.0)

ALT = ("A large square of side 8 is cut into nine pieces. The middle piece is a square marked x squared with side 3. "
       "On each of its four sides lies a rectangle 5/2 wide, marked 5/2 times x. The four corners are small squares "
       "of side 5/2, each marked 25/4. The middle square and the four rectangles together are shaded and make 39.")


@figure("f12-arab-first-figure", size=(2.6, 2.6), aspect="equal", alt=ALT)
def draw(cv):
    a, b = Q, Q + X
    cv.region([(a, a), (b, a), (b, b), (a, b)], color="series1")
    for r in ([(a, 0), (b, 0), (b, a), (a, a)], [(a, b), (b, b), (b, S), (a, S)],
              [(0, a), (a, a), (a, b), (0, b)], [(b, a), (S, a), (S, b), (b, b)]):
        cv.region(r, color="series2")
    cv.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=style.CURVE)
    for t in (a, b):
        cv.segment((t, 0), (t, S), color="ink", width=style.VECTOR)
        cv.segment((0, t), (S, t), color="ink", width=style.VECTOR)
    m = S / 2
    cv.label((m, m), "x^2", pos="center")
    for p in ((m, a / 2), (m, b + a / 2), (a / 2, m), (b + a / 2, m)):
        cv.label(p, r"\tfrac{5}{2}x", pos="center", size="footnotesize")
    for p in ((a / 2, a / 2), (b + a / 2, a / 2), (a / 2, b + a / 2), (b + a / 2, b + a / 2)):
        cv.label(p, r"\tfrac{25}{4}", pos="center", size="footnotesize")
    cv.brace((a, S), (b, S), "x")
    cv.brace((b, S), (S, S), r"\tfrac{5}{2}")
