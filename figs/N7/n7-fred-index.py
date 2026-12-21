"""N7, Chapter 9, fig:fred-index. The right and the left shift on the unit vectors of l^2.

S e_n = e_{n+1}: S is injective, and its range is the set of the x with x_1 = 0, which misses e_1, so the cokernel
has dimension 1 and ind S = -1. S* e_{n+1} = e_n and S* e_1 = 0: the kernel of S* is spanned by e_1, S* is onto,
and ind S* = 1. Each panel draws e_1 to e_5 twice, the domain above and the target below, with the arrows of the
map. The program checks the maps on the first terms.
"""

from mhb.figlib import FULL, figure

N = 5
TOP, BOT = 1.0, 0.0


def shift_right(x):
    return [0] + x[:-1]


def shift_left(x):
    return x[1:] + [0]


for n in range(1, N):
    e = [1 if k == n else 0 for k in range(1, N + 2)]
    assert shift_right(e).index(1) + 1 == n + 1
    if n > 1:
        assert shift_left(e).index(1) + 1 == n - 1
assert shift_left([1] + [0] * N) == [0] * (N + 1)

ALT = ("Two panels. Each shows the unit vectors e_1 to e_5 as dots in a row at the top, the domain, and again in a "
       "row at the bottom, the target. Left, the right shift S: an arrow goes from each top e_n to the bottom "
       "e_{n+1}, and the bottom e_1 is circled, since no arrow reaches it. Right, the left shift S*: an arrow goes "
       "from each top e_{n+1} to the bottom e_n, and the top e_1 has an arrow to a separate dot labelled 0.")


def rows(c):
    for k in range(1, N + 1):
        c.point((k, TOP), r=1.5)
        c.point((k, BOT), r=1.5)
        c.label((k, TOP), f"e_{k}", pos="above", size="scriptsize", gap=3)
        c.label((k, BOT), f"e_{k}", pos="below", size="scriptsize", gap=3)
    c.text((N + 0.7, TOP), r"\dots", size="scriptsize")
    c.text((N + 0.7, BOT), r"\dots", size="scriptsize")


def link(c, p, q, col):
    c.arrow((p[0] + 0.06 * (q[0] - p[0]), p[1] - 0.08), (q[0] - 0.06 * (q[0] - p[0]), q[1] + 0.1), color=col,
            width=0.7)


@figure("n7-fred-index", size=(FULL, 1.6), panels=2, share=True, aspect="auto", alt=ALT)
def index(left, right):
    rows(left)
    for k in range(1, N):
        link(left, (k, TOP), (k + 1, BOT), "series1")
    left.circle((1, BOT), 0.22, color="series2", width=0.8)
    left.label((1, BOT), r"\operatorname{coker} S", pos="left", size="scriptsize", color="series2", gap=10)
    left.caption = r"$S$: $\operatorname{ind} S = -1$"
    rows(right)
    for k in range(2, N + 1):
        link(right, (k, TOP), (k - 1, BOT), "series1")
    right.point((0, BOT), r=1.5, color="series2")
    right.label((0, BOT), "0", pos="below", size="scriptsize", color="series2", gap=3)
    link(right, (1, TOP), (0, BOT), "series2")
    right.label((1, TOP), r"\ker S^*", pos="left", size="scriptsize", color="series2", gap=8)
    right.caption = r"$S^*$: $\operatorname{ind} S^* = 1$"
