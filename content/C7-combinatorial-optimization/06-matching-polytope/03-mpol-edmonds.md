---
title: The perfect matching polytope
---

Put $\frac13$ on each of the nine edges of the prism, the graph of @sec:mpol-opening. Each vertex has the sum 1. The cut between the triangles $abc$ and $def$ has the value $3 \cdot \frac13 = 1$, so its inequality is tight. Can you write this point as a mixture of perfect matchings without solving equations?

Shrink the triangle $def$ to one vertex $z$. What remains is a $K_4$ on $a, b, c, z$ with $\frac13$ on each edge. This is the mixture of its three perfect matchings
$$ \{az, bc\}, \qquad \{bz, ac\}, \qquad \{cz, ab\} $$
with equal weights. Now shrink the other triangle to a vertex $y$. The matchings on this side are $\{dy, ef\}$, $\{ey, df\}$ and $\{fy, de\}$. The edges $az$ and $dy$ are both the edge $ad$ of the prism. So the first matchings on both sides fit together to $\{ad, bc, ef\}$. The others fit in the same way, and the point is the mixture of three perfect matchings of the prism. @fig:mpol-tight-cut shows this.

::: figure fig:mpol-tight-cut {fig=c7-mpol-tight-cut width=0.95}
Top: the prism with the value 1/3 on each edge and the tight cut between the triangles, drawn as a dashed line. Bottom: the graphs that arise when one side is shrunk to a square vertex. In each of them one perfect matching is thick. The two matchings share the edge $ad$ of the cut, and together they are a perfect matching of the prism.
:::

This trick is the center of a proof of the main theorem.

::: theorem thm:mpol-edmonds (Edmonds: the perfect matching polytope) {lean="none: Mathlib has no polytopes of matchings in general graphs"}
Let $G = (V, E)$ be a graph without loops. Then $\operatorname{PM}(G)$ is the set of all $x \in \mathbb{R}^E$ with
$$ x \ge 0, \qquad x(\delta(v)) = 1 \ (v \in V), \qquad x(\delta(U)) \ge 1 \ (U \subseteq V \text{ odd}) . $$
In particular, $G$ has a perfect matching if and only if this system has a solution.
:::

Let $Q(G)$ be the set of the solutions. It is a polyhedron, and it is bounded: each edge has an end, so $0 \le x_e \le 1$. By @eq:wmat-odd-cut each incidence vector of a perfect matching is in $Q(G)$, so $\operatorname{PM}(G) \subseteq Q(G)$. Both proofs show the other inclusion. For this it is enough that each corner of $Q(G)$ is in $\operatorname{PM}(G)$, because a bounded polyhedron is the hull of its corners (@prop:cvxs-minkowski-weyl-bounded).

## First proof: from the algorithm

::: proof
Let $x$ be a corner of $Q(G)$. The set $\{x\}$ is a face of $Q(G)$ by @thm:pldy-faces. So there is a row $c$ for which $x$ is the only point of $Q(G)$ with the smallest value $cx$. Take $c$ as the costs of the edges, and run the algorithm of @thm:wmat-edmonds-weighted.

The minimum of $cx$ over $Q(G)$ is the matching program of @def:wmat-dual. (That program has no inequalities for sets with one vertex, but they follow from the equations.) It has a finite optimum, so the dual values are bounded by @prop:pldy-duality. Hence the algorithm does not give its second answer. It returns a perfect matching $M$ and a dual solution with the value $c(M)$. No point of $Q(G)$ has a smaller value than a dual solution. So $\chi^M$ is a point of $Q(G)$ with the smallest value, and $x = \chi^M$.
:::

The proof is short because Chapter 5 did the work. The algorithm finds for *each* cost $c$ a matching and a proof that the inequalities of $Q(G)$ allow nothing better. The next proof does not use any algorithm.

## Second proof: shrink both sides of a tight cut

::: proof
We use induction on $\lvert V \rvert + \lvert E \rvert$. If $\lvert V \rvert$ is odd, both sets are empty, since $x(\delta(V)) = 0$. If $V$ is empty, there is only one point. So let $\lvert V \rvert = n \ge 2$ be even, and let $x$ be a corner of $Q(G)$.

*Case 1: some edge has $x_e = 0$.* Delete $e$. The other values are a point of $Q(G - e)$. By induction it is a mixture of perfect matchings of $G - e$, and these are perfect matchings of $G$ too.

*Case 2: all $x_e$ are positive, and $x(\delta(U)) = 1$ for some odd set $U$ with $3 \le \lvert U \rvert \le n - 3$.* Shrink $V \setminus U$ to one vertex $z$ and delete the loops. The new graph $G_1$ has the edges of $E[U]$ and of $\delta(U)$, perhaps with parallel edges at $z$. The values $x_e$ on its edges form a point $x^1$ of $Q(G_1)$. For the sum at $z$ is $x(\delta(U)) = 1$. And of an odd set of $G_1$ and its complement, one does not contain $z$. This one is an odd subset of $U$, and its cut in $G_1$ is its cut in $G$. In the same way shrink $U$, and get a graph $G_2$ with a point $x^2$ of $Q(G_2)$.

Both graphs have fewer vertices than $G$ and no more edges. By induction
$$ x^1 = \sum_M \lambda_M \chi^M, \qquad x^2 = \sum_N \mu_N \chi^N , $$
where $M$ and $N$ run through the perfect matchings of $G_1$ and $G_2$. Each $M$ and each $N$ contains exactly one edge of $\delta(U)$, since this is the star of the new vertex. For $f \in \delta(U)$ the weights $\lambda_M$ of all $M$ that contain $f$ have the sum $x_f$, and so do the weights $\mu_N$ of all $N$ that contain $f$. If $M$ and $N$ share the edge $f$, then $M \cup N$ is a perfect matching of $G$. Give it the weight
$$ \frac{\lambda_M \mu_N}{x_f} . $$ {#eq:mpol-glue}
For a fixed $M$ with the edge $f$, the sum of these weights over all $N$ with the edge $f$ is $\lambda_M x_f / x_f = \lambda_M$. So the sum of all weights is 1, and each edge $e$ of $G_1$ gets the value $\sum_{M \ni e} \lambda_M = x_e$. By symmetry the same holds for each edge of $G_2$. So $x$ is a mixture of perfect matchings.

*Case 3: neither of the two.* Then all tight constraints at $x$ are equations of vertices, or say the same as such an equation. By @prop:cvxs-extreme-active there are $\lvert E \rvert$ independent ones among them, so $\lvert E \rvert \le n$. Each vertex has at least one edge, because its sum is 1. We claim that some vertex has only one. If not, each vertex has at least two edges, and $2 \lvert E \rvert \ge 2n$. So $\lvert E \rvert = n$, all $n$ equations are independent, and each vertex has exactly two edges. Then $G$ consists of cycles without common vertices. If a cycle has an odd vertex set $U$, then $x(\delta(U)) = 0$, and $x$ is not in $Q(G)$. If a cycle has an even length, add and subtract the equations of its vertices in turn. Each edge occurs once with each sign, so the result is $0 = 0$, and the equations are dependent. Both are impossible.

So some vertex $v$ has only one edge $e = uv$, and $x_e = 1$. The sum at $u$ is 1 and no value is 0, so $u$ has no other edge. Delete $u$ and $v$. The other values form a point of $Q(G - u - v)$, because all other sums and cuts are the same. By induction it is a mixture of perfect matchings of $G - u - v$. Add $e$ to each of them.
:::

In Case 3 we used that $x$ is a corner. In Case 2 the points $x^1$ and $x^2$ are perhaps no corners. This does no harm, since the induction hypothesis is about all points of $Q(G_1)$ and $Q(G_2)$.

::: example ex:mpol-glue (Weights that differ)
Let a tight cut $\delta(U)$ have two edges $f$ and $g$ with $x_f = \frac34$ and $x_g = \frac14$. On one side there are the matchings $M_1, M_2$ with $f$ and the weights $\frac12, \frac14$, and $M_3$ with $g$ and the weight $\frac14$. On the other side there are $N_1$ with $f$ and the weight $\frac34$, and $N_2, N_3$ with $g$ and the weights $\frac18$. The rule @eq:mpol-glue gives $M_1 \cup N_1$ the weight $\frac12 \cdot \frac34 / \frac34 = \frac12$ and $M_2 \cup N_1$ the weight $\frac14$. The unions $M_3 \cup N_2$ and $M_3 \cup N_3$ get $\frac14 \cdot \frac18 / \frac14 = \frac18$ each. The sum is 1.
:::

## What the theorem gives

The theorem turns a question on the existence of a matching into the search for one point. Take a graph in which each vertex has $r$ edges, and suppose that $n$ is even and that each odd cut has at least $r$ edges. The point with $\frac1r$ on each edge satisfies the whole system. So the graph has a perfect matching, and in fact each edge is in one. In @exr:mpol-regular you write down this argument, and in @exr:mpol-cubic it proves a theorem of Petersen.

The theorem also explains the moats of Chapter 5. The dual of the program $\min \{cx : x \in Q(G)\}$ has one unknown for each vertex and one for each odd cut. These are the circles and the moats.

::: pitfall pit:mpol-even-sets (No inequality for even sets)
The inequality $x(\delta(U)) \ge 1$ is false for sets with an even number of vertices. In $K_4$ the perfect matching $\{12, 34\}$ has no edge in the cut of $\{1, 2\}$. A program that adds violated cuts must therefore look at the parity of the side. A smallest cut among *all* cuts is often even, and it is then of no use.
:::

::: check chk:mpol-edmonds
1. In Case 2, why must the set $U$ have at least three and at most $n - 3$ vertices?
2. The cycle with four vertices has $x_e = \frac12$ on each edge. Is this a corner of $Q(G)$? Which case of the proof does not apply to it, and why?
3. Find a graph with $n = 6$ and a point that satisfies all equations and $x \ge 0$, although the graph has no perfect matching.
4. Where does the second proof use that $x$ satisfies the odd cut inequalities that are not tight?
:::
