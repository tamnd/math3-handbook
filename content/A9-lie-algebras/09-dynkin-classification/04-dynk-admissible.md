---
title: Admissible sets
---

We now forget the lengths and keep only the angles. This removes the arrows, and the remaining question is one of Euclidean geometry.

## Unit vectors with few angles

::: definition def:dynk-admissible (Admissible set)
An **admissible set** is a finite linearly independent set $U$ of vectors of length $1$ in a Euclidean space such that for all $u \neq v$ in $U$
$$ (u, v) \in \left\{0, \ -\tfrac12, \ -\tfrac{\sqrt2}{2}, \ -\tfrac{\sqrt3}{2}\right\} . $$
Its graph has the elements of $U$ as vertices, with $4(u, v)^2$ edges between $u$ and $v$.
:::

::: lean def:dynk-admissible
:::

So two vertices are joined by $0$, $1$, $2$ or $3$ edges. Let $\alpha_1, \dots, \alpha_n$ be a base of $\Phi$. The vectors $\alpha_i/|\alpha_i|$ form an admissible set, by (B1), @lem:rsys-obtuse and @prop:rsys-pairs. Its graph is the Coxeter graph of the base.

Which graphs belong to admissible sets? The vectors are independent, so every combination of them with a nonzero coefficient has positive length. If a graph has too many edges, we can find a combination whose length would be zero or imaginary. The rules below come from good choices of the combination.

::: lemma lem:dynk-admissible-rules (Rules for admissible sets) {lean="none: a geometric argument on admissible sets with long case work; Mathlib does not state it"}
Let $U$ be an admissible set with $n \geq 1$ elements and the graph $\Gamma$.

1. Every subset of $U$ is admissible. Its graph is the part of $\Gamma$ on these vertices.
2. The number of pairs of joined vertices is less than $n$.
3. $\Gamma$ has no cycles, where a cycle has at least three different vertices.
4. At each vertex there are at most three edges, where a double edge counts as two and a triple edge as three.
5. Let $v_1, \dots, v_k \in U$ be a chain of single edges: $v_i$ and $v_{i+1}$ are joined by one edge for $1 \leq i < k$. Replace the $k$ vectors by the one vector $v = v_1 + \dots + v_k$. The new set is admissible. Its graph is $\Gamma$ with the chain shrunk to one vertex $v$, and every edge from the chain to another vertex $u$ becomes an edge from $v$ to $u$.
:::

::: proof
1. All conditions concern only the elements of the subset.

2. The vector $w = \sum_{u \in U} u$ is not $0$, since $U$ is linearly independent. So
$$ 0 < (w, w) = n + \sum_{\{u, u'\}} 2(u, u'), $$ {#eq:dynk-sum-length}
where the sum is over the pairs of different elements. For a joined pair $2(u, u') \leq -1$, and for the other pairs it is $0$. So there are fewer than $n$ joined pairs.

3. The $k$ vertices of a cycle form an admissible set by rule 1. It has at least $k$ joined pairs, against rule 2.

4. Let $v_1, \dots, v_k$ be the vertices that are joined to $u$. By rule 3 no two of them are joined, because $u, v_i, v_j$ would form a cycle. So $v_1, \dots, v_k$ are orthonormal. Since $u$ is not in their span, its orthogonal projection to the span is shorter than $u$. So $\sum_i (u, v_i)^2 < (u, u) = 1$. The number of edges at $u$ is $\sum_i 4(u, v_i)^2 < 4$.

5. The new set is linearly independent. By rule 3 the vertices $v_i$ and $v_j$ with $j > i + 1$ are not joined, since the chain between them would close to a cycle. So $(v, v) = k + 2(k - 1)(-\tfrac12) = 1$. Let $u \in U$ be outside the chain. If $u$ were joined to two vertices of the chain, there would be a cycle. So $u$ is joined to at most one $v_i$. Then $(u, v) = (u, v_i)$, or $(u, v) = 0$ if there is none. In both cases it is one of the four numbers, and $u$ has the same edges to $v$ as to the chain.
:::

@fig:dynk-contraction shows how the last two rules work together. A graph may satisfy rule 4 at each vertex. If we shrink a chain, the edges at its ends meet in one vertex, and there may be too many of them.

::: figure fig:dynk-contraction {fig=a9-dynk-contraction width=0.95}
Rule 5: the chain $v_1, v_2, v_3$ of single edges on the left shrinks to one vertex $v = v_1 + v_2 + v_3$ on the right. The edges to the vertices $a$, $b$, $c$ and $d$ stay, and $v$ has four edges. So by rule 4 neither graph belongs to an admissible set.
:::

## Forbidden graphs

@fig:dynk-forbidden shows four graphs that break the rules.

::: figure fig:dynk-forbidden {fig=a9-dynk-forbidden width=1}
Four graphs that no admissible set has: (a) a cycle, (b) a vertex with four edges, (c) two branch points, (d) two double edges. In (c) and (d) the colored chain shrinks to a vertex with four edges.
:::

::: example ex:dynk-forbidden (Four forbidden graphs)
The graphs of @fig:dynk-forbidden fail for the following reasons.

- A cycle contradicts rule 3.
- A vertex with four single edges contradicts rule 4. So does a vertex with two double edges, or with a triple edge and one more edge.
- A branch point is a vertex with three neighbors. If there are two of them with only single edges between them, take two that are nearest to each other. The chain between them has two more edges at each end. By rule 5 we shrink it to a vertex with four edges, against rule 4.
- If there are two double edges, take two that are nearest to each other, and shrink the chain between them. We get a vertex with two double edges, so again four edges.
:::

We can also see the contradiction in one vector. Let $u$ have four neighbors $v_1, \dots, v_4$ with single edges, no two of them joined. Then
$$ (2u + v_1 + v_2 + v_3 + v_4, \ 2u + v_1 + v_2 + v_3 + v_4) = 4 + 4 + 2 \cdot 2 \cdot 4 \cdot (-\tfrac12) = 0 . $$
But $2u + v_1 + v_2 + v_3 + v_4 \neq 0$ if the vectors are independent. @exr:dynk-rules finds such a vector for each forbidden graph, and this gives a second proof.

The rules do not exclude every wrong graph. A chain of five vertices with the double edge between the second and the third one satisfies all five rules. So does a branch point with three long arms. For these two shapes we need the exact value of an angle, and the next section computes it.

::: check chk:dynk-admissible
1. An admissible set has a triple edge between $u$ and $v$ and a connected graph. How many elements does it have?
2. Use rule 2 to show that the graph of an admissible set with $n$ elements and $n - 1$ joined pairs is connected.
3. Shrink a chain to show that a connected graph with a double edge and a branch point is not the graph of an admissible set.
:::
