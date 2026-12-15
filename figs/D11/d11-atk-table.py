"""D11, Chapter 1, fig:atk-table. The table of the balance problem and the ratios of its neighbouring entries.

The top row is n, the middle row the number f(n) of ways to place the weights 1, 2, ..., 2^(n-1), and the arrows
carry the factor from f(n - 1) to f(n). The method: the program counts f(n) by brute force over all orders and
pans, as examples/D11/smallcases does, for n = 1 to 6, and checks the factors 3, 5, 7, 9, 11.
"""

from mhb.figlib import FULL, figure, tint


def count(n):
    def rec(left, right, rest):
        if not rest:
            return 1
        ways = 0
        for w in rest:
            r = rest - {w}
            ways += rec(left + w, right, r)
            if right + w <= left:
                ways += rec(left, right + w, r)
        return ways
    return rec(0, 0, frozenset(1 << i for i in range(n)))


F = [count(n) for n in range(1, 7)]
assert F == [1, 3, 15, 105, 945, 10395]
assert [F[k] // F[k - 1] for k in range(1, 6)] == [3, 5, 7, 9, 11] and all(F[k] % F[k - 1] == 0 for k in range(1, 6))

W, H = 1.15, 0.5
ALT = ("A table of two rows. The top row gives n from 1 to 6, the bottom row the counts 1, 3, 15, 105, 945 and "
       "10395. Curved arrows between neighbouring counts carry the factors 3, 5, 7, 9 and 11.")


@figure("d11-atk-table", size=(FULL, 1.35), alt=ALT)
def table(c):
    c.label((-0.15, 1.5 * H), "n", pos="left")
    c.label((-0.15, 0.5 * H), "f(n)", pos="left")
    for k, f in enumerate(F):
        x = k * W
        c.polygon([(x, H), (x + W, H), (x + W, 2 * H), (x, 2 * H)], color="ink", width=0.5)
        c.polygon([(x, 0), (x + W, 0), (x + W, H), (x, H)], color="ink", width=0.5, fill=tint("accent", 0.88))
        c.label((x + W / 2, 1.5 * H), str(k + 1), pos="center")
        c.label((x + W / 2, 0.5 * H), f"{f:,}".replace(",", r"\,"), pos="center")
        if k:
            c.arc((x, -0.02), 0.42, 205, 335, color="accent", width=0.8, arrow="->")
            c.label((x, -0.5), rf"\times {F[k] // F[k - 1]}", pos="below", color="accent", size="footnotesize", gap=1)
