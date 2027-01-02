"""A20, Chapter 8, fig:macd-opening. The coefficients of q^n for n <= 30 in phi(q) = prod (1 - q^n) and in phi(q)^3.
Checked: the product, expanded with exact integers, has the coefficient (-1)^j at the pentagonal numbers j(3j - 1)/2
and 0 elsewhere; its cube has the coefficient (-1)^j (2j + 1) at the triangular numbers j(j + 1)/2 and 0 elsewhere.
There are 9 and 8 coefficients that are not 0."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

N = 30


def mul(p, q):
    r = [0] * (N + 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q[:N + 1 - i]):
                r[i + j] += x * y
    return r


phi = [1] + [0] * N
for n in range(1, N + 1):
    phi = [phi[k] - (phi[k - n] if k >= n else 0) for k in range(N + 1)]
cube = mul(mul(phi, phi), phi)

pent = {j * (3 * j - 1) // 2: (-1) ** j for j in range(-10, 11)}
tri = {j * (j + 1) // 2: (-1) ** j * (2 * j + 1) for j in range(0, 10)}
assert phi == [pent.get(k, 0) for k in range(N + 1)]
assert cube == [tri.get(k, 0) for k in range(N + 1)]
assert sum(1 for x in phi if x) == 9 and sum(1 for x in cube if x) == 8

ALT = ("Two stem plots, one above the other, of the coefficients of q^n for n from 0 to 30. Top, for the product "
       "(1 - q)(1 - q^2)(1 - q^3)...: stems of height plus or minus 1 at n = 0, 1, 2, 5, 7, 12, 15, 22, 26, and nothing "
       "elsewhere. Bottom, for its cube: stems 1, -3, 5, -7, 9, -11, 13, -15 at n = 0, 1, 3, 6, 10, 15, 21, 28.")


@figure("a20-macd-opening", size=(FULL, 3.2), panels=2, cols=1, aspect="auto", share=False, alt=ALT)
def draw(top, bottom):
    top.view(-1.5, 32.0, -1.9, 1.9)
    top.axes(0, 30, -1.5, 1.5, xlabel="n", ylabel="", xticks=(5, 10, 15, 20, 25), yticks=(-1, 1), bare="x15")
    top.label((15, 0), "15", pos="above", size="footnotesize", gap=2.6)
    for n, c in enumerate(phi):
        if c:
            top.segment((n, 0), (n, c), color="accent", width=1.0)
            top.point((n, c), r=1.8, color="accent")
    top.label((31.5, 1.3), r"\varphi", pos="center")
    bottom.view(-1.5, 32.0, -17.5, 18.0)
    bottom.axes(0, 30, -16, 16, xlabel="n", ylabel="", xticks=(5, 10, 15, 20, 25), yticks=(-15, -5, 5, 13),
                bare="x15")
    bottom.label((15, 0), "15", pos="above", size="footnotesize", gap=2.6)
    for n, c in enumerate(cube):
        if c:
            bottom.segment((n, 0), (n, c), color="accent", width=1.0)
            bottom.point((n, c), r=1.8, color="accent")
    bottom.label((31.5, 13.0), r"\varphi^3", pos="center")
