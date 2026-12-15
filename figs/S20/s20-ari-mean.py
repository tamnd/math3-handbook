"""S20, Chapter 2, fig:ari-mean (04-ari-middle.md).

(a) Three terms a, b, c of an arithmetic sequence (here 2, 6, 10) on a number line: b is the midpoint, with equal
gaps d on each side. (b) The terms 2, 3.5, 5, 6.5, 8, 9.5 in pairs a_1 + a_6, a_2 + a_5, a_3 + a_4: each pair of
bars stacks to the same height 11.5.
"""
from mhb.figlib import FULL, figure

a, b, c_ = 2, 6, 10
assert b - a == c_ - b and b == (a + c_) / 2
T = [2 + 1.5 * k for k in range(6)]
pairs = [(0, 5), (1, 4), (2, 3)]
assert all(T[i] + T[j] == 11.5 for i, j in pairs)
S = 0.2


@figure("s20-ari-mean", size=(FULL, 2.2), panels=2, share=False, ratios=(1.25, 1), alt="Left: a number line with points a at 2, b at 6 and c at 10. Braces mark the two equal gaps, each d. Right: three columns. Each column stacks two bars: the first and sixth terms, the second and fifth, the third and fourth. All three columns reach the same height, 11.5.")
def mean(p, q):
    p.number_line(0, 12, 1, every=2, size="scriptsize")
    for x, t in ((a, "a"), (b, "b"), (c_, "c")):
        p.point((x, 0), t, pos="above", color="accent", r=2.4)
    p.brace((b - 0.1, -0.7), (a + 0.1, -0.7), "d", size="footnotesize")
    p.brace((c_ - 0.1, -0.7), (b + 0.1, -0.7), "d", size="footnotesize")
    p.caption = r"$b = \frac{a + c}{2}$"
    for col, (i, j) in enumerate(pairs):
        x0, x1 = col * 1.3, col * 1.3 + 0.8
        h1, h2 = T[i] * S, T[j] * S
        q.region([(x0, 0), (x1, 0), (x1, h1), (x0, h1)], color="accent", k=0.8, edge="ink")
        q.region([(x0, h1), (x1, h1), (x1, h1 + h2), (x0, h1 + h2)], color="accent", k=0.5, edge="ink")
        q.label(((x0 + x1) / 2, h1 / 2), f"a_{i + 1}", pos="center", size="scriptsize")
        q.label(((x0 + x1) / 2, h1 + h2 / 2), f"a_{j + 1}", pos="center", size="scriptsize")
    q.segment((-0.2, 11.5 * S), (3.6, 11.5 * S), color="muted", dash="dashed")
    q.label((3.6, 11.5 * S), "11.5", pos="right", size="footnotesize", color="muted")
    q.segment((-0.2, 0), (3.6, 0), color="ink")
    q.caption = "$a_1 + a_6 = a_2 + a_5 = a_3 + a_4$"
