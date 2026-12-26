---
title: When the best is out of reach
---

## Guards in the towns

A guard in a town watches all roads that end there. How many towns need a guard, if each road is to be watched? This asks for a [[vertex-cover|vertex cover]] of the smallest size on the map of @fig:gopt-opening. Try it before you read on.

The smallest vertex cover problem is NP-hard (@cor:ckl-clique-cover). So for a large graph we do not expect a fast algorithm for the best answer. We ask for less: an answer that is near to the best, with a proof.

Here is a simple method. Take a road, put a guard at *both* ends, and delete all roads that are watched now. Repeat this until no road is left. On the map, start with BE. Then AB, BC, BH, DE and EH are watched too. Take AC next, which removes AH, CD and CF. The roads DG and FG remain. Take FG. The guards stand in A, B, C, E, F and G. These are six guards, and the best answer is five.

The method takes two towns for one road, but the waste is limited. The roads BE, AC and FG have no common end, so each solution needs three different guards for them. We used exactly twice this number.

## The ratio

::: definition def:gopt-ratio (Ratio of an algorithm) {lean="none: Mathlib has no approximation algorithms"}
Consider a problem whose instances have nonnegative costs. Let an algorithm return a feasible set $F$ for each instance that has one.

For a minimization problem, the algorithm has the *ratio* $\rho \ge 1$ if $c(F) \le \rho \cdot \operatorname{opt}$ for each such instance. For a maximization problem, it has the ratio $\rho$ with $0 < \rho \le 1$ if $c(F) \ge \rho \cdot \operatorname{opt}$ for each such instance.
:::

A polynomial algorithm with a proved ratio is called an *approximation algorithm*. What does a ratio say, and what does it not say?

- It is a statement about *every* instance. On most instances the answer can be much better than the ratio.
- It speaks about costs, and not about sets. A cover with ratio 2 can have few towns in common with a smallest cover.
- It holds for one problem only. The towns outside a vertex cover form an independent set (@prop:npc-cover-independent). On the map, the matching AH, BE, CF and DG gives all eight towns as a cover. The ratio is $\frac85$, which is fine for a cover. The independent set that is left is empty, and the largest one has three towns. So a ratio for covers gives no ratio for independent sets.

The costs are nonnegative for a reason. If the optimal value is negative, then $2 \operatorname{opt}$ is less than $\operatorname{opt}$, and no answer at all has the ratio 2.

::: theorem thm:gopt-vertex-cover-two (A cover from a maximal matching) {lean="none: Math3/C7/Ch01GraphProblems.lean will state it with SimpleGraph.vertexCoverNum"}
Let $G$ be a finite graph with $n$ vertices and $m$ edges, and $M$ a matching of $G$ to which no edge can be added. The set $X$ of the ends of the edges of $M$ is a vertex cover, and
$$
\lvert X \rvert = 2 \lvert M \rvert \le 2 \beta(G) .
$$
An algorithm that builds $M$ in one pass over the edges takes $O(n + m)$ steps and has the ratio 2 for the smallest vertex cover.
:::

::: proof
Let $e$ be an edge with no end in $X$. Then $e$ has no common end with an edge of $M$, and $M \cup \{e\}$ is a matching. This contradicts the choice of $M$. So each edge has an end in $X$. The edges of $M$ have no common ends, so $\lvert X \rvert = 2 \lvert M \rvert$. Every vertex cover contains an end of each edge of $M$, and these ends are different. So $\lvert M \rvert \le \beta(G)$, which is @prop:match-weak-duality.

The algorithm goes through the list of the edges once. It takes an edge if both ends are unmarked, and it marks the two ends. The marks cost $n$ steps at the start, and each edge costs a constant number of steps. At the end no edge can be added: each edge had a marked end when the algorithm looked at it, or got one then, and marks stay.
:::

No proof can give a smaller ratio for this algorithm. In the graph with one edge it takes two vertices, and one is enough. In @exr:gopt-cover-tight you find graphs of every even size in which the ratio is 2 for each choice of the matching. @fig:gopt-cover shows the map, where the matching BE, AC, FG gives six towns against five.

::: figure fig:gopt-cover {fig=c7-gopt-cover width=0.95}
Two vertex covers of the map, drawn as filled squares. Left: the thick roads BE, AC and FG are a maximal matching, and their six ends are a cover. Right: the five towns A, B, C, E and G are a smallest cover.
:::

Another idea is to take the town with the most unwatched roads first. In @exr:gopt-greedy-cover you show that this method has no constant ratio at all. With a cost for each town the pairs of guards no longer work, since one end of an edge can be expensive and the other one cheap. Chapter 10 treats this case.

## A bound for an unknown number

The proof has a form that comes back in the whole volume. We cannot compute $\beta(G)$ fast, so we compare it and $\lvert X \rvert$ with a third number, here the size of a matching. This number is at most $\beta(G)$, and the algorithm has a relation to it. A common source of such numbers is a second problem, which is easier because it allows more.

::: definition def:gopt-relaxation (Relaxation of a problem) {lean="none: Mathlib has no optimization problems with relaxations"}
Let $P$ be the problem to minimize $f(x)$ over all $x \in X$. A **relaxation** of $P$ is a problem to minimize $g(x)$ over all $x \in Y$, where $X \subseteq Y$ and $g(x) \le f(x)$ for each $x \in X$. For a maximization problem $P$, the relaxation maximizes $g$ over $Y$, with $X \subseteq Y$ and $g(x) \ge f(x)$ for each $x \in X$.
:::

If $x \in X$ is optimal for $P$, then $x \in Y$, and the smallest value of the relaxation is at most $g(x) \le f(x)$. So a relaxation of a minimization problem gives a lower bound for the optimal value, and a relaxation of a maximization problem gives an upper bound. If $X$ is empty, there is nothing to bound. If an optimal solution $x$ of the relaxation lies in $X$ and $g(x) = f(x)$, then $x$ is optimal for $P$.

The word "relaxation" has another meaning in algorithms for shortest paths. There one relaxes an edge ([[edge-relaxation|edge relaxation]] in D12), and this improves a distance. That is another thing.

::: example ex:gopt-relaxations (Two relaxations on the map)
*The tour and the network.* Let $X$ be the family of the tours of the eight towns, and $Y$ the family of all sets of pairs that connect the towns. Each tour connects the towns, so $X \subseteq Y$, and the costs are the same. The smallest cost in $Y$ is 31: a pair without a road can be replaced by the roads of a shortest way, so the pairs give nothing better than the roads. Hence each tour has at least 31 km. The shortest tour has 38 km. A small change gives more. A tour minus one of its pairs still connects the towns, and each pair costs at least 4, so each tour has at least $31 + 4 = 35$ km.

*The vertex cover and a linear program.* Give each town $v$ a number $x_v$, with $x_v = 1$ for a guard and $x_v = 0$ for no guard. A cover is a vector of zeros and ones with $x_u + x_v \ge 1$ for each road $uv$. Now allow all real numbers $x_v \ge 0$. This is a [[linear-program|linear program]],
$$
\min \sum_{v} x_v \quad \text{subject to} \quad x_u + x_v \ge 1 \ \text{for each road } uv, \quad x \ge 0 .
$$
The vector with $x_v = \frac12$ for each town has the value 4. No vector has a smaller value: add the inequalities of the four roads AH, BE, CF and DG, which contain each town once. So the relaxation has the value 4, and it proves that a cover has at least four towns.

The smallest cover has five, so the relaxation misses the value by 1. Suppose that four guards are enough. The triangle BEH needs two of them, and the cycle C, D, G, F needs the other two. So A has no guard, and its neighbors B, C and H have one. The cycle has a guard in C, so the other one is in G. Then nobody watches the road DE.
:::

An algorithm that has a relation to the relaxation has a relation to the optimum. Suppose that a minimization problem has a relaxation with the value $r$, and that the algorithm always returns a set with $c(F) \le \rho r$. Then $c(F) \le \rho r \le \rho \operatorname{opt}$. When you read about a ratio, ask which of the two inequalities was proved. The first one is stronger. It also says that $\operatorname{opt} \le \rho r$, so the relaxation itself is never far from the truth. In Chapter 10 this is the standard way to a ratio.

For some problems there is a limit below which no polynomial algorithm can have a ratio, unless P equals NP. Such proofs belong to D14, and Chapter 10 states some of the results.

::: check chk:gopt-ratio
1. The algorithm of @thm:gopt-vertex-cover-two returns a cover with 100 vertices. What do you know about the smallest cover?
2. Give a relaxation of the pairs question in which a town can be in no pair or in several pairs, but the number of the pairs is $n / 2$. Which value does it have on the map?
3. Why is a ratio with respect to $\operatorname{opt}$ not useful for a problem with negative costs?
:::
