---
title: How many minimum cuts
---

@thm:mcut-karger gives each minimum cut its own lower bound. One run returns one cut, so the bounds of all the minimum cuts must add up to at most 1. This simple remark counts the minimum cuts, and a small change of the algorithm counts the cuts that are close to the minimum. In this section we count a cut by its two sides: $(S, V \setminus S)$ and $(V \setminus S, S)$ are the same cut, and the run returns this cut when its two final groups are $S$ and $V \setminus S$.

## The minimum cuts

::: corollary cor:mcut-count (The number of minimum cuts) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
A connected multigraph with $n \ge 2$ vertices has at most $\binom{n}{2}$ minimum cuts.
:::

::: proof
Let $C_1, \dots, C_N$ be the minimum cuts, and let $A_i$ be the event that a run of @alg:mcut-contract returns $C_i$. A run returns exactly one cut, so the events $A_1, \dots, A_N$ are disjoint. By @thm:mcut-karger each has probability at least $1/\binom{n}{2}$. Hence
$$ \frac{N}{\binom{n}{2}} \le \sum_{i=1}^{N} \mathbb{P}(A_i) = \mathbb{P}(A_1 \cup \dots \cup A_N) \le 1 , $$
and $N \le \binom{n}{2}$.
:::

The bound is reached. Let $n \ge 3$, and walk once around the cycle $C_n$. A cut $(S, V \setminus S)$ is crossed each time that the walk passes from $S$ to $V \setminus S$ or back. The walk ends where it starts, and it visits both sides, so it crosses an even number of times, and at least twice. So each cut of $C_n$ has an even number of edges, at least 2. Any two edges split the cycle into two paths, and the two paths are the two sides of a cut with exactly these two edges. So $\lambda(C_n) = 2$, and the minimum cuts are the $\binom{n}{2}$ pairs of edges.

::: example ex:mcut-cycle (The cycle with six vertices)
For $C_6$ each run of @alg:mcut-contract returns a minimum cut. A contraction of a cycle with $j \ge 4$ vertices is a cycle with $j - 1$ vertices, and a contraction of a triangle leaves two vertices joined by two parallel edges, a cut of size 2. So the $\binom{6}{2} = 15$ events $A_i$ of the proof above have the total probability 1. Each has probability at least $1/15$, so each has probability exactly $1/15$. @fig:mcut-cycle shows the 15 cuts. The same argument shows that each minimum cut of $C_n$ comes out with probability exactly $1/\binom{n}{2}$, so @thm:mcut-karger cannot be improved for any $n \ge 3$.
:::

::: figure fig:mcut-cycle {fig=d15-mcut-cycle width=0.9}
The 15 minimum cuts of the cycle $C_6$, in five columns and three rows. In each hexagon the two edges of the cut are drawn in color. The vertices of one side are drawn as open circles, and those of the other side as filled dots.
:::

Most graphs have far fewer minimum cuts. The graph $K_4$ has 4 of the 6 that @cor:mcut-count allows, and $K_n$ has $n$ of them for $n \ge 3$ (@exr:mcut-complete). The graph of @fig:mcut-bridge has only one, the bridge.

## Near-minimum cuts

For a number $\alpha \ge 1$, an $\alpha$-minimum cut of $G$ is a cut with at most $\alpha \lambda(G)$ edges. A **near-minimum cut** is an $\alpha$-minimum cut for some fixed $\alpha$ that does not depend on the size of the graph. The 1-minimum cuts are the minimum cuts. To count the others, stop the contractions earlier, when $r$ vertices are left, and then take a random cut of the $r$ groups.

::: proposition prop:mcut-near-minimum (The number of near-minimum cuts) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $G$ be a connected multigraph with $n \ge 2$ vertices, and let $\alpha \ge 1$ be a number such that $r = 2\alpha$ is an integer. If $r \le n$, then $G$ has at most $(2^{r-1} - 1) \binom{n}{r}$ $\alpha$-minimum cuts. For each $r \ge 2$, $G$ has fewer than $n^{2\alpha}$ $\alpha$-minimum cuts.
:::

::: proof
Let $k = \lambda(G) \ge 1$. First let $r \le n$. Run @alg:mcut-contract, but stop it when $r$ vertices are left. Then choose uniformly at random one of the cuts of this multigraph with $r$ vertices, and return the cut of $G$ between the groups of its two sides. A multigraph with $r$ vertices has $2^{r-1} - 1$ cuts: there are $2^r - 2$ sets $S'$ with $\emptyset \ne S' \ne V$, and each cut has two of them.

Fix a cut $C$ with $|C| \le \alpha k = rk/2$. Suppose that the first $j$ rounds picked no edge of $C$, and let $H$ be the multigraph after them, with $i = n - j$ vertices. As in the proof of @thm:mcut-karger, all edges of $C$ are edges of $H$, and $H$ has at least $ik/2$ edges, since $\lambda(H) \ge k$. So the next round picks an edge of $C$ with probability at most
$$ \frac{rk/2}{ik/2} = \frac{r}{i} . $$
The rounds run for $i = n, n - 1, \dots, r + 1$, so no edge of $C$ is picked with probability at least
$$ \prod_{i=r+1}^{n} \Bigl(1 - \frac{r}{i}\Bigr) = \prod_{i=r+1}^{n} \frac{i - r}{i} = \frac{(n - r)!}{n!/r!} = \binom{n}{r}^{-1} . $$
In that case each of the $r$ groups lies on one side of $C$, so $C$ is the cut of $G$ that belongs to one of the $2^{r-1} - 1$ cuts of the last multigraph. The random choice takes it with probability $1/(2^{r-1} - 1)$. So the procedure returns $C$ with probability at least $1/((2^{r-1} - 1)\binom{n}{r})$. The procedure returns one cut, so the events for different cuts $C$ are disjoint, and, as in the proof of @cor:mcut-count, there are at most $(2^{r-1} - 1)\binom{n}{r}$ such cuts.

For the strict bound, $\binom{n}{r} = n(n-1) \cdots (n-r+1)/r! < n^r/r!$, since $r \ge 2$ and $n - 1 < n$. Also $2^{r-1} \le r!$, by induction on $r$: it holds for $r = 1$, and the step from $r$ to $r + 1$ multiplies the left side by 2 and the right side by $r + 1 \ge 2$. Hence
$$ (2^{r-1} - 1) \binom{n}{r} < 2^{r-1} \cdot \frac{n^r}{r!} \le n^r = n^{2\alpha} . $$
Finally let $r > n$. All the cuts of $G$ number $2^{n-1} - 1 < 2^{n-1} \le n^{n-1} < n^r$, since $n \ge 2$.
:::

For $\alpha = 1$ the proposition gives $\binom{n}{2}$ again. For $\alpha = 3/2$ it gives at most $3 \binom{n}{3} < n^3$ cuts with at most $3\lambda(G)/2$ edges. @exr:mcut-any-alpha removes the condition that $2\alpha$ is an integer, and @exr:mcut-sampling uses the count to show that a random sample of the edges keeps the sizes of all cuts in proportion.

::: example ex:mcut-near-complete (Near-minimum cuts of the complete graph)
In $K_n$ the cut with a side of $s$ vertices has $s(n - s)$ edges, and $\lambda(K_n) = n - 1$. For $1 \le s \le n/2$ the size $s(n - s)$ grows with $s$. Take $\alpha = 2$, so that $r = 4$, and let $n \ge 8$. A side of 2 vertices gives $2(n - 2) \le 2(n - 1)$ edges, so these cuts are 2-minimum. A side of 3 vertices gives $3(n - 3)$ edges, and $3(n - 3) > 2(n - 1)$ exactly when $n > 7$.

So the 2-minimum cuts of $K_n$ are the $n$ cuts with a side of one vertex and the $\binom{n}{2}$ cuts with a side of two vertices, $n(n + 1)/2$ in all. For $n = 10$ there are 55 of them. @prop:mcut-near-minimum allows $7 \binom{10}{4} = 1470$, and the simpler bound $n^{2\alpha}$ is $10^4$. The proposition is an upper bound for all graphs, and the dense graph $K_n$ is far below it.
:::

::: check chk:mcut-count

1. How many minimum cuts does $C_5$ have? With what probability does one run return the cut with the sides $\{1, 2\}$ and $\{3, 4, 5\}$, where the vertices are numbered along the cycle?
2. For $n = 10$ and $\alpha = 2$, compute the bound $(2^{r-1} - 1) \binom{n}{r}$ and compare it with $n^{2\alpha}$.
3. A run of the procedure of the proof returns one cut. Why does the count need this?
:::
