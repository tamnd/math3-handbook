"""N7, Chapter 1, fig:bsp-c-c0. The convergent sequence x_n = 1 - 2/n and its image T x in c_0.

T is the isomorphism of c onto c_0 in the proof of prop:bsp-c-c0: T x = (L, x_1 - L, x_2 - L, ...) with
L = lim x_n. Here L = 1, ||x|| = 1 (at n = 1) and ||T x|| = 2 (at the second place), so the bound ||T|| <= 2 is
attained. The program checks these numbers and that T^{-1} T x = x on the terms that it draws.
"""

from mhb.figlib import FULL, figure

N = 12
L = 1.0


def x(n):
    return 1 - 2 / n


def tx(k):
    return L if k == 1 else x(k - 1) - L


def back(k):
    return tx(k + 1) + tx(1)            # (T^{-1} y)_k = y_{k+1} + y_1


assert all(abs(back(n) - x(n)) < 1e-12 for n in range(1, 200))
assert max(abs(x(n)) for n in range(1, 10000)) == 1.0
assert max(abs(tx(k)) for k in range(1, 10000)) == 2.0
assert abs(tx(2) + 2) < 1e-12 and all(abs(tx(k)) < 2 for k in range(3, 10000))

ALT = ("Two bar charts. Left, the sequence x with x_n = 1 - 2/n for n = 1 to 12. It has a bar of height -1 at "
       "n = 1 and no bar at n = 2, then bars of height 1/3, 1/2 and so on, rising toward a dashed line at height 1, "
       "the limit L. Right, the sequence T x for the places k = 1 to 13. It has a bar of height 1 at place 1, which "
       "holds L, then bars of height -2, -1, -2/3, -1/2 and so on, which shrink toward 0.")


def bars(c, values, count, ylo, yticks, labels, name):
    c.axes(0, count + 0.8, ylo, 1.25, xlabel="", ylabel="", xticks=[1, 5, 10], yticks=yticks, yticklabels=labels,
           xticklabels=["", "", ""], over=0.06)
    for k in (1, 5, 10):            # the label of a place goes on the side of the axis away from its bar
        c.label((k, 0), str(k), pos="above" if values(k) < 0 else "below", size="footnotesize", gap=2.6)
    c.label((count + 0.86, 0), name, pos="above left" if values(count) < 0 else "below left", gap=2)
    for k in range(1, count + 1):
        h = values(k)
        if h != 0:
            c.region([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, h), (k - 0.3, h)], color="accent", k=0.55,
                     edge="accent", width=0.5)


@figure("n7-bsp-c-c0", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def c_c0(left, right):
    bars(left, x, N, -1.2, [-1, 1], ["-1", "1"], "n")
    left.segment((0, L), (N + 0.6, L), color="muted", width=0.6, dash="dashed")
    left.label((N + 0.6, L), "L", pos="above left", size="scriptsize", gap=2)
    left.caption = "$x_n = 1 - 2/n$"
    bars(right, tx, N + 1, -2.2, [-2, -1, 1], ["-2", "-1", "1"], "k")
    right.caption = "$T x$"
