"""S18, Chapter 4, fig:expf-ladder (05-expf-vs-powers.md).

Bars of n^2 (light) and 2^n (dark) for n = 1..8, with the values written above the bars.
"""
from mhb.figlib import FULL, figure

N = range(1, 9)
assert [n * n for n in N] == [1, 4, 9, 16, 25, 36, 49, 64]
assert [2 ** n for n in N] == [2, 4, 8, 16, 32, 64, 128, 256]
assert [n for n in N if 2 ** n == n * n] == [2, 4] and [n for n in N if 2 ** n < n * n] == [3]
assert all(2 ** n > n * n for n in N if n >= 5)
W = 0.36


@figure("s18-expf-ladder", size=(FULL, 2.2), aspect="auto", alt="Pairs of bars for n = 1 to 8: a light bar of height n squared and a dark bar of height 2 to the n, with the values written above them. The pairs are equal at n = 2 (4 and 4) and n = 4 (16 and 16); at n = 3 the light bar is taller (9 against 8). From n = 5 on the dark bar is taller, and at n = 8 it reaches 256 against 64.")
def ladder(c):
    c.axes(0.2, 8.7, 0, 275, xlabel="n", ylabel="", xticks=list(N), yticks=[64, 128, 192, 256])
    for n in N:
        s, p = n * n, 2 ** n
        c.region([(n - W, 0), (n, 0), (n, s), (n - W, s)], color="muted", k=0.75, edge="muted")
        c.region([(n, 0), (n + W, 0), (n + W, p), (n, p)], color="accent", k=0.25, edge="accent")
        c.label((n - W / 2, s), str(s), pos="above", size="tiny", color="muted")
        c.label((n + W / 2, p), str(p), pos="above", size="tiny", color="accent")
    c.region([(1.0, 240), (1.3, 240), (1.3, 256), (1.0, 256)], color="muted", k=0.75, edge="muted")
    c.text((1.4, 248), "$n^2$", pos="right", size="footnotesize")
    c.region([(1.0, 212), (1.3, 212), (1.3, 228), (1.0, 228)], color="accent", k=0.25, edge="accent")
    c.text((1.4, 220), "$2^n$", pos="right", size="footnotesize")
