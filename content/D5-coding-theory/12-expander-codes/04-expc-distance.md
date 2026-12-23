---
title: Distance from expansion
---

A codeword is a word whose errors no check sees. If the positions of its nonzero letters had a unique neighbour, that check would see exactly one nonzero letter. This cannot be.

::: theorem thm:expc-distance (Expansion gives distance)
Let $H$ be a matrix over $\mathbb{F}_q$ whose Tanner graph is a $(c, \gamma, \alpha)$ bipartite expander with $\alpha \ge 1/2$, and let $C = \{x : Hx^{\mathsf T} = 0\}$. Then every nonzero codeword of $C$ has weight more than $\gamma n$. So if $C \ne \{0\}$, then $d(C) > \gamma n$.
:::

::: proof
Let $x \in C$ be nonzero, and let $S$ be the set of positions with $x_i \ne 0$. Suppose that $|S| \le \gamma n$. By @thm:expc-unique the set $S$ has a unique neighbour $j$, joined to $i \in S$ only. In the sum $\sum_k h_{jk} x_k = 0$ only the term $h_{ji} x_i$ is not 0. This is a contradiction. The claim on $d(C)$ follows from @thm:lcod-min-weight.
:::

::: lean thm:expc-distance
:::

The proof does not look at the entries of $H$. Any nonzero numbers on the edges give the same bound.

::: definition def:expc-expander-code (Expander code)
Let $G$ be a $(c, \gamma, \alpha)$ bipartite expander with $\alpha \ge 1/2$ and with checks of degree at most $d$. The binary code $C(G)$ is an **expander code** of $G$.
:::

::: lean def:expc-expander-code
:::

The bound $d$ matters for the decoder: it limits the work at one check. For the distance it plays no role.

::: example ex:expc-lines-distance (The code of points and lines)
The graph of @ex:expc-lines gives a binary code of length 169 and dimension 36, with checks of degree 13. By @thm:expc-distance its minimum distance is at least 7. A direct argument gives more. Let $i$ be a position with a letter 1. Each of its 11 checks has a second letter 1, and these are 11 different positions, since two points have at most one common line. So the distance is at least 12.
:::

## Good codes from random graphs

In the random graph of @thm:expc-random a check can have a large degree. We split such checks.

::: proposition prop:expc-good (Expander codes are asymptotically good) {lean="none: rests on thm:expc-random"}
Let $0 < R < 1$. There are $\gamma > 0$ and $d$ with the following property. For all large $n$ there is a $(5, \gamma, 3/4)$ bipartite expander $G$ with $n$ positions and checks of degree at most $d$, and $C(G)$ has rate at least $R$. These codes form an asymptotically good family.
:::

::: proof
Let $\beta = (1 - R)/2$ and $m = \lceil \beta n \rceil$. Since $3/4 < 1 - 1/5$, @thm:expc-random gives a $\gamma$ such that for all large $n$ some graph $G_0$ with $m$ checks is a $(5, \gamma, 3/4)$ bipartite expander.

Let $d = \lceil 20/(1 - R) \rceil$. Replace each check of degree $D \ge 1$ in $G_0$ by $\lceil D/d \rceil$ checks. Divide its $D$ edges among them so that each gets at most $d$ edges, and at least one. Omit checks of degree 0. Call the new graph $G$. Each position still has five different checks. A check in $N(S)$ is replaced by checks of which at least one is joined to $S$. So $|N(S)|$ does not get smaller, and $G$ is a $(5, \gamma, 3/4)$ bipartite expander too.

The degrees $D$ have the sum $5n$, and $\lceil D/d \rceil \le 1 + D/d$. So $G$ has at most
$$ m + \frac{5n}{d} \le \frac{(1 - R)n}{2} + 1 + \frac{(1 - R)n}{4} = \frac{3(1 - R)n}{4} + 1 $$
checks. For $n \ge 4/(1 - R)$ this is at most $(1 - R)n$. By @prop:expc-ldpc-rate the rate of $C(G)$ is at least $R$. By @thm:expc-distance the relative distance is more than $\gamma$.
:::

The rate can be any number below 1, but then $\gamma$ is small. The codes on the Gilbert-Varshamov curve of Chapter 4 have a much larger distance. The expander codes have something else: their graph tells a decoder what to do.

::: check chk:expc-distance
1. A Tanner graph is a $(5, 1/100, 3/5)$ bipartite expander with 2000 positions. What does @thm:expc-distance, which needs $\alpha \ge 1/2$, say about the distance of a code $C \ne \{0\}$ of this graph?
2. Where does the proof of @prop:expc-good use $c = 5$? Would $c = 4$ do?
3. A check of degree 7 is split with $d = 3$. How many new checks are there, and why is the new code contained in the old one?
:::
