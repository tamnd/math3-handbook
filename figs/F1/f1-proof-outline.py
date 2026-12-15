"""F1, Chapter 12, fig:proof-outline. The proof that there is a prime above each n, drawn as a tree of goals.

The root is the statement. The first step ("let n, let m = n! + 1") leaves the goal "some prime p > n". Three steps
split it: m >= 2, m has a prime divisor p, and p > n. The last one is by contradiction: from p <= n follow
p | n! and p | m, so p | 1, which is impossible. The method: the program checks the tree on the numbers of
the text, n = 3, 4, 5, 6, where m = 7, 25, 121, 721 and the least prime divisors are 7, 5, 11, 7, all above n.
"""

from math import factorial

from mhb.figlib import FULL, figure, tint


def least_prime_divisor(m):
    d = 2
    while m % d:
        d += 1
    return d


for n, m, p in [(3, 7, 7), (4, 25, 5), (5, 121, 11), (6, 721, 7)]:
    assert factorial(n) + 1 == m and least_prime_divisor(m) == p and p > n

ALT = ("A tree of boxes, read from the top. The root box says: for each n there is a prime p greater than n. An "
       "arrow marked 'let n, m = n! + 1' leads to the box 'a prime p greater than n'. From it three arrows lead to "
       "three boxes: 'm at least 2', 'm has a prime divisor p', and 'p greater than n'. The first two are shaded. "
       "From 'p greater than n' an arrow marked 'suppose p at most n' leads to the shaded box 'p divides n! "
       "and p divides m', and an arrow from it leads to the box 'p divides 1', which has a cross.")

H = 0.42


def box(c, x, y, w, text, shaded=False, color="ink"):
    fill = tint("muted", 0.82) if shaded else "white"
    c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.08, color=color, width=0.6, fill=fill)
    c.text((x, y), text, size="footnotesize", color=color)


def link(c, p, q, words=None, side="right"):
    c.arrow((p[0], p[1] - H / 2), (q[0], q[1] + H / 2), color="muted", width=0.6)
    if words:
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        c.text((mx + (0.08 if side == "right" else -0.08), my), words, pos=side, size="scriptsize", color="muted")


@figure("f1-proof-outline", size=(FULL, 3.3), alt=ALT)
def outline(c):
    root, g1 = (3.0, 0.0), (3.0, -1.1)
    box(c, *root, 3.4, r"$\forall n \; \exists p$: $p$ prime and $p > n$", color="accent")
    link(c, root, g1, r"let $n \in \mathbb{N}$, $m = n! + 1$")
    box(c, *g1, 2.6, r"$\exists p$: $p$ prime and $p > n$")
    kids = [(0.9, -2.2), (3.0, -2.2), (5.1, -2.2)]
    box(c, *kids[0], 1.5, r"$m \geq 2$", shaded=True)
    box(c, *kids[1], 2.2, r"$m$ has a prime divisor $p$", shaded=True)
    box(c, *kids[2], 1.5, r"$p > n$")
    for k in kids:
        link(c, g1, k)
    leaves = [(4.4, -3.3), (6.4, -3.3)]
    box(c, *leaves[0], 2.3, r"$p \mid n!$ and $p \mid m$", shaded=True)
    box(c, *leaves[1], 1.2, r"$p \mid 1$", color="accent")
    link(c, kids[2], (5.1, -3.3), r"suppose $p \leq n$")
    c.arrow((leaves[0][0] + 1.15, leaves[0][1]), (leaves[1][0] - 0.6, leaves[1][1]), color="muted", width=0.6)
    x, y = leaves[1][0] + 0.75, leaves[1][1]
    c.segment((x - 0.1, y - 0.1), (x + 0.1, y + 0.1), color="accent", width=1.0)
    c.segment((x - 0.1, y + 0.1), (x + 0.1, y - 0.1), color="accent", width=1.0)
