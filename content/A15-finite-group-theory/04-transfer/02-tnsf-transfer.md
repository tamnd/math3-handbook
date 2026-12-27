---
title: The transfer
---

Let $H$ be a subgroup of $G$. If we replace each element of $G$ by a representative of its coset, we make an error in $H$. The transfer is the product of these errors. One coset gives an element of $H$ that depends on a choice, but over all cosets the choices cancel. For this the errors must commute, so we compute in the abelian group $H/H'$.

In this section $G$ may be infinite. Only the index of $H$ must be finite.

## Definition

Let $H$ be a subgroup of $G$ of finite index $n$, and let $t_1, \dots, t_n$ be representatives of the left cosets, so that $G$ is the disjoint union of $t_1H, \dots, t_nH$. For $g \in G$ left multiplication by $g$ permutes the cosets. So there are a permutation $\sigma_g$ of $\{1, \dots, n\}$ and elements $h_i(g) \in H$ with
$$
gt_i = t_{\sigma_g(i)}\,h_i(g) , \qquad 1 \le i \le n .
$$ {#eq:tnsf-correction}
@fig:tnsf-definition shows the elements in this equation.

::: figure fig:tnsf-definition {fig=a15-tnsf-definition width=0.95}
Three cosets of $H$ and an element $g$ that moves them in a cycle. The dashed box on the right is the first coset again. A filled dot is a representative $t_i$, and a hollow dot is $gt_i$. The hollow dot lies in the right coset, but not on the representative. The vertical arrow is right multiplication by the correction $h_i(g)$.
:::

::: definition def:tnsf-transfer (Transfer) {lean="none: MonoidHom.transfer in Mathlib is the transfer followed by a homomorphism from the subgroup to a commutative group"}
Let $H$ be a subgroup of finite index $n$ in $G$. The **transfer homomorphism** from $G$ to $H/H'$ is the map
$$
V_{G \to H} : G \to H/H', \qquad V_{G \to H}(g) = \prod_{i=1}^n h_i(g)\,H' ,
$$ {#eq:tnsf-transfer}
with the elements $h_i(g)$ of @eq:tnsf-correction.
:::

The letter $V$ comes from the German word Verlagerung. Since $H/H'$ is abelian, the order of the factors does not matter. If $H$ is abelian, we write $V_{G \to H}(g)$ as an element of $H$. The name in the definition already contains two claims, and we prove them now.

::: theorem thm:tnsf-homomorphism (The transfer is a homomorphism) {lean="none: MonoidHom.transfer in Mathlib is defined as a homomorphism and contains the statement"}
Let $H$ be a subgroup of finite index in $G$. The map $V_{G \to H}$ does not depend on the representatives $t_1, \dots, t_n$, and it is a homomorphism.
:::

::: proof
*Homomorphism.* Fix the representatives, and let $g, g' \in G$. Put $i' = \sigma_{g'}(i)$. Then
$$
gg't_i = g\,t_{i'}\,h_i(g') = t_{\sigma_g(i')}\,h_{i'}(g)\,h_i(g') .
$$
So the correction of $gg'$ at $i$ is $h_i(gg') = h_{\sigma_{g'}(i)}(g)\,h_i(g')$. Take the product over all $i$ in $H/H'$. When $i$ runs through $1, \dots, n$, so does $\sigma_{g'}(i)$. So the first factors give $V_{G \to H}(g)$, and the second factors give $V_{G \to H}(g')$.

*Independence.* Other representatives of the same cosets are $t_i' = t_ik_i$ with $k_i \in H$. The permutation $\sigma = \sigma_g$ is the same for both choices, since it only depends on the cosets. We compute
$$
gt_i' = gt_ik_i = t_{\sigma(i)}\,h_i(g)\,k_i = t_{\sigma(i)}' \, k_{\sigma(i)}^{-1}h_i(g)k_i .
$$
The new corrections are $k_{\sigma(i)}^{-1}h_i(g)k_i$. In the abelian group $H/H'$ their product is the product of the $h_i(g)$, times all $k_i$, divided by all $k_{\sigma(i)}$. The last two products are equal, because $\sigma$ is a permutation.
:::

A homomorphism from $G$ to an abelian group is trivial on $G'$ (@prop:hom-abelianization). So the transfer gives information only on the abelian group $G/G'$. If $G = G'$, it is always trivial. We will use this in the other direction: if the transfer is nontrivial, then $G' \ne G$.

## The formula with cycles

The definition needs $n$ corrections. Often a better choice of the representatives makes nearly all of them equal to 1.

::: lemma lem:tnsf-evaluation (Evaluation of the transfer) {lean="none: Mathlib has the formula as MonoidHom.transfer_eq_prod_quotient_orbitRel_zpowers_quot, in terms of orbits"}
Let $H$ be a subgroup of finite index $n$ in $G$, and let $g \in G$. Let $r_1, \dots, r_k$ be the lengths of the cycles of $g$ on the cosets of $H$, and choose a coset $s_jH$ in the cycle number $j$. Then $r_1 + \dots + r_k = n$, each element $s_j^{-1}g^{r_j}s_j$ lies in $H$, and
$$
V_{G \to H}(g) = \prod_{j=1}^k s_j^{-1}g^{r_j}s_j\,H' .
$$ {#eq:tnsf-evaluation}
:::

::: proof
The cycle number $j$ consists of the different cosets $s_jH, gs_jH, \dots, g^{r_j - 1}s_jH$, and $g^{r_j}s_jH = s_jH$. The last equation says that $s_j^{-1}g^{r_j}s_j \in H$. The cycles contain every coset once, so the $r_j$ add up to $n$.

By @thm:tnsf-homomorphism we may take the elements $g^es_j$ with $0 \le e < r_j$ as representatives. For $e < r_j - 1$ the product $g \cdot g^es_j$ is again a representative, and the correction is 1. For $e = r_j - 1$ we have
$$
g \cdot g^{r_j - 1}s_j = g^{r_j}s_j = s_j \cdot s_j^{-1}g^{r_j}s_j ,
$$
and the correction is $s_j^{-1}g^{r_j}s_j$, see @fig:tnsf-cycles.
:::

::: figure fig:tnsf-cycles {fig=a15-tnsf-cycles width=0.8}
A cycle of length 5 of $g$ on the cosets of $H$. The representatives are $s, gs, \dots, g^4s$. Four steps need no correction. The last step ends in the coset $sH$, at the element $g^5s = s \cdot s^{-1}g^5s$.
:::

::: example ex:tnsf-s3 (From $S_3$ to a subgroup of order 2)
Let $G = S_3$ and $H = \langle (1\ 2) \rangle$. We first use the definition, for $g = (1\ 2\ 3)$. Take $t_1 = 1$, $t_2 = (1\ 3)$ and $t_3 = (2\ 3)$. The products are
$$
gt_1 = t_2\,(1\ 2), \qquad gt_2 = t_3, \qquad gt_3 = t_1\,(1\ 2) .
$$
So the corrections are $(1\ 2)$, $1$ and $(1\ 2)$, and $V_{G \to H}(g) = 1$.

With @lem:tnsf-evaluation there is less to do. The coset $tH$ corresponds to the point $t(3)$, because $H$ is the stabilizer of 3. So the cycles of $g$ on the cosets are its cycles on $\{1, 2, 3\}$.

| $g$ | cycles on the points | factors $s_j^{-1}g^{r_j}s_j$ | $V_{G \to H}(g)$ |
| --- | --- | --- | --- |
| $1$ | three of length 1 | $1,\ 1,\ 1$ | $1$ |
| $(1\ 2\ 3)$, $(1\ 3\ 2)$ | one of length 3 | $g^3 = 1$ | $1$ |
| $(1\ 2)$ | $\{3\}$, $\{1, 2\}$ | $(1\ 2)$, $g^2 = 1$ | $(1\ 2)$ |
| $(1\ 3)$ | $\{2\}$, $\{1, 3\}$ | $(2\ 3)(1\ 3)(2\ 3) = (1\ 2)$, $g^2 = 1$ | $(1\ 2)$ |
| $(2\ 3)$ | $\{1\}$, $\{2, 3\}$ | $(1\ 3)(2\ 3)(1\ 3) = (1\ 2)$, $g^2 = 1$ | $(1\ 2)$ |

The kernel is $A_3$. The transfer to the other subgroup, $V_{S_3 \to A_3}$, is trivial. The reason is that $S_3/S_3'$ has order 2 and $A_3$ has order 3.
:::

::: example ex:tnsf-s4 (From $S_4$ to a Sylow 2-subgroup)
Let $G = S_4$ and let $P$ be the group of order 8 that $(1\ 2\ 3\ 4)$ and $(1\ 3)$ generate. Its derived subgroup is $P' = \{1, (1\ 3)(2\ 4)\}$. The three cosets of $P$ correspond to the three ways to cut $\{1, 2, 3, 4\}$ into two pairs, and $P$ is the stabilizer of $\{1, 3\}, \{2, 4\}$.

Let $g = (1\ 2\ 3\ 4)$. It fixes this partition and exchanges the other two. So there is one cycle of length 1 with $s_1 = 1$, and one of length 2. For the second one take an $s_2$ that sends the partition of $P$ to $\{1, 2\}, \{3, 4\}$. Then $s_2^{-1}g^2s_2 = s_2^{-1}(1\ 3)(2\ 4)s_2$ lies in $V_4$ and is not $(1\ 3)(2\ 4)$. Modulo $P'$ it is $(1\ 2)(3\ 4)$. Hence
$$
V_{G \to P}(g) = (1\ 2\ 3\ 4)\,(1\ 2)(3\ 4)\,P' = (1\ 3)\,P' .
$$
This is not the trivial coset. The group $G/G'$ has order 2, so the image of the transfer is $\{P', (1\ 3)P'\}$, and the kernel is $A_4$. In the quotient $P/P'$ of order 4, the transfer reaches only a half. Section 4.6 explains such losses for an abelian $P$.
:::

::: check chk:tnsf-transfer
1. Compute $V_{S_3 \to A_3}((1\ 2))$ directly from the definition.
2. What is $V_{G \to H}$ for $H = G$, and for $H = 1$ if $G$ is finite?
3. Let $g \in G$ fix no coset of $H$, and let its order be a prime $p$. Find $V_{G \to H}(g)$.
:::
