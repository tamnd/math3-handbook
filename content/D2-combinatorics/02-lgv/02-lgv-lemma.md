---
title: The lemma
---

The determinant of the path matrix is a signed sum over the permutations. This section reads each term of that sum as a family of paths, and then cancels the families in which two paths meet. What remains are the families of paths that do not touch. This is the **Lindström-Gessel-Viennot lemma**.

## Families of paths

::: definition def:lgv-path-family (Path family)
Let $G$ be a finite acyclic directed graph with sources $a_1, \dots, a_k$ and sinks $b_1, \dots, b_k$. A **path family** is a pair $(\sigma, \mathbf{P})$ of a permutation $\sigma$ of $[k]$ and a list $\mathbf{P} = (P_1, \dots, P_k)$ in which $P_i$ is a path from $a_i$ to $b_{\sigma(i)}$. Its sign is $\operatorname{sgn} \sigma$ and its weight is $w(\mathbf{P}) = w(P_1) w(P_2) \cdots w(P_k)$.
:::

::: lean def:lgv-path-family
:::

::: definition def:lgv-nonintersecting (Nonintersecting path family)
A path family is **nonintersecting** if no two of its paths have a common vertex. Two paths that have a common vertex meet there.
:::

::: lean def:lgv-nonintersecting
:::

Paths that meet may cross or only touch, and a common vertex can be an end of a path. In @fig:lgv-opening the three paths do not meet, so they form a nonintersecting family with $\sigma$ the identity.

By @thm:det-formula,
$$ \det M = \sum_{\sigma} \operatorname{sgn} \sigma \prod_{i=1}^{k} m(a_i, b_{\sigma(i)}) = \sum_{\sigma} \operatorname{sgn} \sigma \prod_{i=1}^{k} \sum_{P_i \colon a_i \to b_{\sigma(i)}} w(P_i) . $$
Expand the product of the sums: a term picks one path $P_i$ from $a_i$ to $b_{\sigma(i)}$ for each $i$. So
$$ \det M = \sum_{(\sigma, \mathbf{P})} \operatorname{sgn} \sigma \; w(\mathbf{P}) , $$ {#eq:lgv-det-families}
the sum over all path families. In the language of Chapter 1, $\det M$ is the signed sum of the set of path families, with the sign $\operatorname{sgn} \sigma$ and the weight $w(\mathbf{P})$.

## The tail swap

::: theorem thm:lgv-lemma (The Lindström-Gessel-Viennot lemma) {lean="none: the sign-reversing tail-swap involution on path families is long"}
Let $G$ be a finite acyclic directed graph with weights in a commutative ring, with sources $a_1, \dots, a_k$, sinks $b_1, \dots, b_k$ and path matrix $M$. Then
$$ \det M = \sum_{(\sigma, \mathbf{P}) \text{ nonintersecting}} \operatorname{sgn} \sigma \; w(\mathbf{P}) , $$ {#eq:lgv-lemma}
the sum over the nonintersecting path families.
:::

::: proof
By @eq:lgv-det-families, $\det M$ is the signed sum of all path families. We give an involution $\iota$ on the path families that fixes the nonintersecting ones, keeps the weight and reverses the sign of the others. Then @thm:invol-signed-sum gives @eq:lgv-lemma.

Let $(\sigma, \mathbf{P})$ be a family in which two paths meet. Let $i$ be the least index such that $P_i$ meets another path. Let $v$ be the first vertex of $P_i$ that lies on another path, and let $j$ be the least index $j \ne i$ such that $v$ lies on $P_j$. Write $P_i = H_i T_i$ and $P_j = H_j T_j$, where the head $H$ runs up to $v$ and the tail $T$ runs from $v$ on. The [tail swap]{.idx} gives the new paths
$$ P'_i = H_i T_j , \qquad P'_j = H_j T_i , $$
and keeps all other paths. Now $P'_i$ goes from $a_i$ to $b_{\sigma(j)}$ and $P'_j$ from $a_j$ to $b_{\sigma(i)}$. So the new family belongs to the permutation $\sigma' = \sigma \circ (i \; j)$, which has the opposite sign by @lem:sign-exchange. The new paths use the same edges as the old ones, so the weight stays the same.

It remains to show that a second tail swap gives back $(\sigma, \mathbf{P})$. For this it is enough that the new family has the same $i$, $v$ and $j$. The set of vertices covered by $P'_i$ and $P'_j$ together is the set covered by $P_i$ and $P_j$. So a path $P_l$ with $l < i$ meets no other path in the new family either, and $P'_i$ still meets $P'_j$ at $v$. So $i$ stays. The vertices of $P'_i$ before $v$ are those of $H_i$. None of them lies on an old path other than $P_i$. They are not on $T_i$ either, since a path does not repeat a vertex. So none lies on $P'_j$ or on another path, and $v$ stays. The paths through $v$ are $P'_i$, $P'_j$ and the same other paths as before, so $j$ stays.
:::

@fig:lgv-tail-swap shows one swap. The two paths meet twice, but only the first meeting point on $P_1$ counts, and after the swap it is still the first one.

::: figure fig:lgv-tail-swap {fig=d2-lgv-tail-swap width=1.0}
The tail swap. Left: $P_1$ from $A_1$ to $B_1$, solid, and $P_2$ from $A_2$ to $B_2$, dashed, meet first at $v$. Right: after $v$ each path follows the other, so the new paths end at $B_2$ and $B_1$. A second swap at $v$ gives the old paths back.
:::

::: pitfall
The three choices must not change under the swap. A rule such as "take the least pair $i < j$ of paths that meet, and swap at their first common vertex" can fail with three paths. After the swap, $P'_i$ carries the tail of $P_j$, which may meet a path $P_l$ with $l < j$ that $P_i$ did not meet. Then the next swap uses the pair $(i, l)$ and does not undo the first one. When you design such a map, check that each choice is the same for the new family (@exr:lgv-swap-involution).
:::

In the example of @fig:lgv-path-matrix, the lemma says that the six terms of the determinant collapse to the nonintersecting families. There are four of them, all with $\sigma$ the identity. If $a_2$ goes through $v_1$, then $a_1$ must go straight to $b_1$, and $a_3$ goes either way, which gives two families of weight 2. If $a_2$ goes through $v_2$, then $a_3$ goes straight to $b_3$, and $a_1$ goes either way, which gives two families of weight 1. The sum is $2 + 2 + 1 + 1 = 6 = \det M$. The test `TestLemmaOnGrids` checks the lemma on 300 small grids with random sources, sinks and weights, against the function `SignedFamilies`, which lists the nonintersecting families one by one.

The lemma has no condition on the positions of the sources and sinks, and the sum may have terms of both signs. The next section finds when only the identity permutation survives. Then the determinant is a count, with no signs.

::: check chk:lgv-lemma
1. Write down the six terms of $\det M$ for the matrix of @fig:lgv-path-matrix. Which permutations give a nonzero term?
2. In the left panel of @fig:lgv-tail-swap, the paths meet at $v = (2, 2)$ and at $(3, 3)$. Swap the tails at $(3, 3)$ instead. Then apply the swap of the proof to the result. Do you get the old pair back?
:::
