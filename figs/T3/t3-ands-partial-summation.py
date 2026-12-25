"""T3, Chapter 1, fig:ands-partial-summation. Partial summation as two ways to cut one area.

The sum of tau(n) f(n) for n up to 6 with f(t) = 4/(t + 1). The program checks that both sides of the formula agree."""

from _ands import tau
from mhb.figlib import FULL, figure, tint

N = 6
A = [0]
for n in range(1, N + 1):
    A.append(A[-1] + tau(n))


def f(t):
    return 4 / (t + 1)


left = sum(tau(n) * f(n) for n in range(1, N + 1))
right = A[N] * f(N) + sum(A[n] * (f(n) - f(n + 1)) for n in range(1, N))
assert A[N] == 14 and abs(left - right) < 1e-12
ALT = ("Two panels with the same staircase area, of width 14. (a) Six columns side by side, with the widths 1, 2, 2, 3, 2, "
       "4 and falling heights f(1) to f(6). (b) The same area cut into horizontal strips. The light rectangle at the "
       "bottom has the width A(6) = 14 and the height f(6). Above it five strips get shorter, down to the width A(1) = 1 "
       "at the top.")


@figure("t3-ands-partial-summation", size=(FULL, 2.0), panels=2, share=True, aspect="auto", alt=ALT)
def partial(c, d):
    for k in (c, d):
        k.axes(0, A[N], 0, 2, xlabel="", ylabel="", xticks=A[1:], yticks=(), over=0.4, zero="",
               xticklabels=["" for _ in A[1:]])
    for n in range(1, N + 1):
        c.polygon([(A[n - 1], 0), (A[n], 0), (A[n], f(n)), (A[n - 1], f(n))], fill=tint("accent", 0.7), color="ink",
                  width=0.6)
        c.label(((A[n - 1] + A[n]) / 2, 0), rf"\tau({n})", pos="below", size="scriptsize", gap=4)
    c.label((0, f(1)), "f(1)", pos="left", size="footnotesize")
    c.label((A[N], f(6)), "f(6)", pos="above left", size="footnotesize", gap=2)
    d.polygon([(0, 0), (A[N], 0), (A[N], f(N)), (0, f(N))], fill=tint("accent", 0.88), color="ink", width=0.6)
    d.label((A[N] / 2, f(N) / 2), "A(6)\\, f(6)", pos="center", size="footnotesize")
    for n in range(1, N):
        d.polygon([(0, f(n + 1)), (A[n], f(n + 1)), (A[n], f(n)), (0, f(n))], fill=tint("accent", 0.7), color="ink",
                  width=0.6)
        y = (f(n) + f(n + 1)) / 2 if n < 4 else f(n) - 0.01
        d.label((A[n], y), f"A({n})", pos="right", size="scriptsize", gap=2)
    d.label((0, f(1)), "f(1)", pos="left", size="footnotesize")
    d.label((0, f(N)), "f(6)", pos="left", size="footnotesize")
