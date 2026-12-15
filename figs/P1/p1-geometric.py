"""P1, Chapter 5, fig:dl-geometric. The geometric law with p = 0.3 and its lack of memory.

Panel (a): P(T = n) = 0.7^{n-1} 0.3 for n = 1, ..., 12, with the bars for n > 3 darker. Panel (b): the darker bars moved
3 places to the left and divided by P(T > 3) = 0.343, drawn over the outlines of the bars of panel (a). The program
checks that the moved bars equal the original ones.
"""

from mhb.figlib import FULL, figure, style, tint

P = 0.3
G = {n: (1 - P) ** (n - 1) * P for n in range(1, 16)}
TAIL = (1 - P) ** 3
assert abs(TAIL - 0.343) < 1e-12
assert all(abs(G[n + 3] / TAIL - G[n]) < 1e-12 for n in range(1, 13))

ALT = ("Two bar charts over 1 to 12. (a) Bars that shrink by the factor 0.7 at each step, starting at 0.3; the bars "
       "from 4 on are darker. (b) The darker bars moved three places left and scaled up; they fill exactly the "
       "outlines of the first bars.")

H = 7.0
M = 12


def bar(c, x, h, fill):
    c.polygon([(x - 0.33, 0), (x + 0.33, 0), (x + 0.33, h), (x - 0.33, h)], fill=fill, color="ink", width=style.GRID)


@figure("p1-geometric", size=(FULL, 2.0), panels=2, share=True, aspect="auto", alt=ALT)
def geom(a, b):
    for n in range(1, M + 1):
        bar(a, n, G[n] * H, tint("accent", 0.35 if n > 3 else 0.8))
    a.axes(0.4, M + 0.6, 0, 0.32 * H, xlabel="n", ylabel="", xticks=[1, 4, 8, 12], yticks=[0.1 * H, 0.2 * H, 0.3 * H],
           yticklabels=["0.1", "0.2", "0.3"], origin=(0.4, 0), zero="")
    a.brace((3.6, 0.13 * H), (M + 0.4, 0.13 * H), r"T > 3", size="scriptsize")
    a.caption = r"$\mathbb{P}(T = n)$"
    for n in range(1, M + 1):
        h = G[n] * H
        b.polygon([(n - 0.33, 0), (n + 0.33, 0), (n + 0.33, h), (n - 0.33, h)], color="muted", width=style.VECTOR,
                  dash="dashed")
    for n in range(4, M + 4):
        bar(b, n - 3, G[n] / TAIL * H, tint("accent", 0.35))
    b.axes(0.4, M + 0.6, 0, 0.32 * H, xlabel="n", ylabel="", xticks=[1, 4, 8, 12], yticks=[0.1 * H, 0.2 * H, 0.3 * H],
           yticklabels=["0.1", "0.2", "0.3"], origin=(0.4, 0), zero="")
    b.caption = r"$\mathbb{P}(T - 3 = n \mid T > 3)$"
