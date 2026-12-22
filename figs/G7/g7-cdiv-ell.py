"""G7, Chapter 8, fig:cdiv-ell. The numbers l(nO) for the line and for y^2 = h(x) with deg h = 2g + 1, g = 1, 2, 3.

The program counts the monomials x^i and x^i y with pole order at most n. It checks n + 1 - g <= l(nO) <= n + 1, with
equality on the left from n = 2g - 1 on and not before.
"""

from mhb.figlib import WIDE, figure, style

N = 8


def ell(g, n):
    if g == 0:
        return n + 1
    e = 2 * g + 1
    return sum(1 for i in range(n + 1) for j in (0, 1) if 2 * i + e * j <= n)


for g in range(4):
    v = [ell(g, n) for n in range(40)]
    assert all(max(n + 1 - g, 1) <= a <= n + 1 for n, a in enumerate(v))
    assert all(v[n] == n + 1 - g for n in range(max(2 * g - 1, 0), 40))
    assert g == 0 or v[2 * g - 2] == g > 2 * g - 1 - g
assert [ell(2, n) for n in range(7)] == [1, 1, 2, 2, 3, 4, 5]

ALT = ("Four small charts of l(nO) for n from 0 to 8, for genus 0, 1, 2 and 3. Two dashed lines of slope 1 are the bounds. "
       "The dots start between them and lie on the lower line from n = 2g - 1 on.")


@figure("g7-cdiv-ell", size=(WIDE * 0.95, 1.75), panels=4, alt=ALT, aspect="auto")
def dims(cs):
    for g, c in enumerate(cs):
        c.view(-1.6, N + 1.3, -1.6, N + 2.2)
        c.axes(0, N, 0, N + 1, xlabel="n", ylabel="", xticks=[4, 8], yticks=[4, 8] , over=0.5, zero="")
        c.segment((0, 1), (N, N + 1), color="muted", width=style.CTRL, dash="dashed")
        if g:
            c.segment((g - 1, 0), (N, N + 1 - g), color="muted", width=style.CTRL, dash="dashed")
        for n in range(N + 1):
            c.point((n, ell(g, n)), color="accent", r=1.5)
        c.label((2.6, N + 0.9), f"g = {g}", pos="center", size="footnotesize")
