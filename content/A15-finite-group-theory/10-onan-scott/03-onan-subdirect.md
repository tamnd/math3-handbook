---
title: Subdirect products
---

The diagonal $\{(a, a) : a \in A_5\}$ of $A_5 \times A_5$ maps onto both factors, but it is not the whole product. In a point stabilizer $N_x$ of the third shape the same happens with $k$ factors. We first describe the case of two arbitrary groups, and then the case of many simple groups.

::: definition def:onan-subdirect (Subdirect product, full diagonal subgroup) {lean="none: Mathlib states Goursat's lemma without this name"}
A subgroup $D$ of $A_1 \times \dots \times A_k$ is a **subdirect product** of $A_1, \dots, A_k$ if each projection $D \to A_i$ is surjective.

Let $T_1, \dots, T_k$ be isomorphic to $T$. A **full diagonal subgroup** of $T_1 \times \dots \times T_k$ is a subgroup
$$
\{(\alpha_1(t), \alpha_2(t), \dots, \alpha_k(t)) : t \in T\}
$$ {#eq:onan-full-diagonal}
with isomorphisms $\alpha_i \colon T \to T_i$.
:::

A full diagonal subgroup is isomorphic to $T$, and it is a subdirect product. For $T^k$ the subgroup of all $(t, t, \dots, t)$ is the *standard* diagonal.

## Two factors

::: lemma lem:onan-goursat (Goursat's lemma) {lean="none: Mathlib has it as a theorem on the image in the product of the quotients, and the tie is not made yet"}
Let $D$ be a subdirect product of $A$ and $B$. Let $A_0 = \{a \in A : (a, 1) \in D\}$ and $B_0 = \{b \in B : (1, b) \in D\}$. Then $A_0 \trianglelefteq A$ and $B_0 \trianglelefteq B$, and there is an isomorphism $\theta \colon A/A_0 \to B/B_0$ with
$$
D = \{(a, b) \in A \times B : \theta(aA_0) = bB_0\} .
$$ {#eq:onan-goursat}
Conversely, for normal subgroups $A_0 \trianglelefteq A$, $B_0 \trianglelefteq B$ and an isomorphism $\theta \colon A/A_0 \to B/B_0$, the set @eq:onan-goursat is a subdirect product of $A$ and $B$.
:::

This is **Goursat's lemma**, and @fig:onan-goursat shows an example. The proof reads the relation "$(a, b)$ lies in $D$" as a map from $A$ to the cosets of $B_0$.

::: proof
Let $a \in A$ and $a_0 \in A_0$. There is a $b \in B$ with $(a, b) \in D$, and $(a, b)(a_0, 1)(a, b)^{-1} = (aa_0a^{-1}, 1)$ lies in $D$. So $aa_0a^{-1} \in A_0$, and $A_0$ is normal in $A$. In the same way $B_0$ is normal in $B$.

Let $(a, b)$ and $(a, b')$ lie in $D$. Then $(1, b^{-1}b') \in D$, so $bB_0 = b'B_0$. Hence $f(a) = bB_0$ for any $b$ with $(a, b) \in D$ is a well-defined map $f \colon A \to B/B_0$. It is a homomorphism, since $D$ is closed under products, and it is surjective, since $D$ maps onto $B$. We have $f(a) = B_0$ if and only if $(a, b) \in D$ for some $b \in B_0$. As $(1, b) \in D$ for this $b$, this says $(a, 1) \in D$, so $a \in A_0$. By the first isomorphism theorem (@thm:hom-first-isomorphism) $f$ gives an isomorphism $\theta \colon A/A_0 \to B/B_0$. If $(a, b) \in D$, then $\theta(aA_0) = bB_0$. If $\theta(aA_0) = bB_0$, choose $b'$ with $(a, b') \in D$. Then $b = b'b_0$ with $b_0 \in B_0$, and $(a, b) = (a, b')(1, b_0) \in D$.

For the converse, the set @eq:onan-goursat is a subgroup because $\theta$ is a homomorphism. It maps onto $A$, since each coset $\theta(aA_0)$ contains some $b$, and it maps onto $B$ because $\theta$ is surjective.
:::

::: figure fig:onan-goursat {fig=a15-onan-goursat width=0.6}
A subdirect product $D$ of $A$ and $B$ as a set of points in the square $A \times B$. The cosets of $A_0$ divide the horizontal side and the cosets of $B_0$ the vertical side. The shaded cells are $D$. There is one in each column and one in each row, because $\theta$ is a bijection between the cosets.
:::

So $|D| = |A| \cdot |B_0|$. The lemma is strongest when $A$ and $B$ have few normal subgroups. Let $A$ and $B$ be simple. Then $A_0$ is $1$ or $A$. If $A_0 = A$, then $B_0 = B$ and $D = A \times B$. If $A_0 = 1$, then $B_0 = 1$, and $D$ is the graph of an isomorphism from $A$ to $B$. In @exr:onan-lean-goursat a computer checks a proof of this case.

## Many nonabelian simple factors

In $(\mathbb{Z}/2)^3$ the subgroup $\{(a, b, a + b)\}$ is a subdirect product of three simple groups. Each two coordinates are independent of each other, and still they determine the third. For nonabelian simple groups this cannot happen: the coordinates fall into blocks. Inside a block one coordinate determines all others, and there is no relation between different blocks.

::: lemma lem:onan-scott (Scott's lemma) {lean="none: not in Mathlib"}
Let $T_1, \dots, T_k$ be finite nonabelian simple groups, and let $D$ be a subdirect product of them. Then there is exactly one partition of $\{1, \dots, k\}$ into blocks $\Delta_1, \dots, \Delta_r$ such that
$$
D = D_1 \times \dots \times D_r ,
$$ {#eq:onan-scott}
where $D_j$ is a full diagonal subgroup of $\prod_{i \in \Delta_j} T_i$.
:::

The plan is as follows. Two coordinates determine each other if the two projections of $D$ have the same kernel. This gives the blocks. Then we take one coordinate from each block and show that these coordinates are independent. This is the place where commutators, and so the condition "not abelian", come in.

::: proof
Let $K_i$ be the kernel of the projection $p_i \colon D \to T_i$. Then $D/K_i \cong T_i$ is simple, so $K_i$ is a maximal normal subgroup of $D$. Put $i$ and $j$ in the same block if $K_i = K_j$. In this case $p_j = \beta p_i$ for an isomorphism $\beta \colon T_i \to T_j$.

*Different kernels are independent.* Let $K_1, \dots, K_r$ be different, after a change of the numbers. We show by induction on $r$ that $D \to T_1 \times \dots \times T_r$ is surjective. For $r = 1$ this is the hypothesis. Let $r \ge 2$ and $M = K_1 \cap \dots \cap K_{r-1}$. We claim that $p_r(M) = T_r$. As $p_r$ is surjective and $M$ is normal in $D$, the group $p_r(M)$ is normal in $T_r$. So it is $T_r$ or $1$, and we must exclude $1$.

For $j < r$ the product $K_jK_r$ is a normal subgroup of $D$ that is larger than the maximal normal subgroup $K_r$, since $K_j \ne K_r$ and both are maximal. So $K_jK_r = D$ and $p_r(K_j) = T_r$. Let $y_1, \dots, y_{r-1} \in T_r$, and choose $x_j \in K_j$ with $p_r(x_j) = y_j$. The iterated commutator
$$
[\dots[[x_1, x_2], x_3], \dots, x_{r-1}]
$$ {#eq:onan-iterated}
(this is $x_1$ if $r = 2$) lies in each $K_j$ with $j < r$, because $K_j$ is normal and one of the entries lies in it. So it lies in $M$, and $p_r(M)$ contains the iterated commutator of $y_1, \dots, y_{r-1}$. If $p_r(M) = 1$, then all these commutators are trivial. But $T_r$ is simple and not abelian, so its center is $1$. If $[u, y] = 1$ for all $y \in T_r$, then $u = 1$. From the last entry back to the first one we find that $y_1 = 1$ for each $y_1 \in T_r$. This is false. So $p_r(M) = T_r$.

Now let $(t_1, \dots, t_r)$ be given. By induction there is $d \in D$ with $p_j(d) = t_j$ for $j < r$. Choose $m \in M$ with $p_r(m) = p_r(d)^{-1}t_r$. Then $dm$ has the coordinates $t_1, \dots, t_r$.

*The product.* Let $\Delta_1, \dots, \Delta_r$ be the blocks and $i_j$ the smallest element of $\Delta_j$. For $i \in \Delta_j$ let $\alpha_i \colon T_{i_j} \to T_i$ be the isomorphism with $p_i = \alpha_ip_{i_j}$. So the coordinates of $d \in D$ in the block $\Delta_j$ are the elements $\alpha_i(t_j)$, where $t_j = p_{i_j}(d)$. By the first part $t_1, \dots, t_r$ can be chosen freely. Hence $D$ is the product of the groups $D_j = \{(\alpha_i(t))_{i \in \Delta_j} : t \in T_{i_j}\}$.

*Uniqueness.* If $D$ has the form @eq:onan-scott for some partition, then two coordinates in the same block have the same kernel. Two coordinates in different blocks have different kernels, because one of them can be $1$ while the other is not. So the partition is the one above.
:::

We can say it in one more way: if $D$ has $r$ blocks, then $|D| = |T|^r$ when all $T_i$ are isomorphic to $T$. For $r = 1$ we have a full diagonal subgroup, and for $r = k$ the whole product.

::: lemma lem:onan-self-normalizing (Subdirect products normalize only themselves) {lean="none: not in Mathlib"}
Let $D$ be a subdirect product of nonabelian simple groups $T_1, \dots, T_k$, and let $N = T_1 \times \dots \times T_k$. Then $N_N(D) = D$.
:::

::: proof
By @lem:onan-scott it is enough to look at one block, so let $D$ be a full diagonal subgroup. With the isomorphisms $\alpha_i$ we may replace each $T_i$ by $T$, so that $D$ is the standard diagonal of $T^k$. Let $(n_1, \dots, n_k)$ normalize $D$. Then for each $t \in T$ all the elements $n_itn_i^{-1}$ are equal. So $n_1^{-1}n_i$ commutes with every $t$. Since $Z(T) = 1$, we get $n_i = n_1$ for all $i$, and the element lies in $D$.
:::

::: example ex:onan-twisted-diagonal (A diagonal of $A_5^3$ with automorphisms)
Let $T = A_5$, $\tau = (1\ 2)$ and $g = (1\ 2\ 3)$. The set
$$
D = \{(t, \ \tau t \tau^{-1}, \ gtg^{-1}) : t \in A_5\}
$$ {#eq:onan-example-diagonal}
is a full diagonal subgroup of $A_5^3$. For $t = (1\ 2\ 3\ 4\ 5)$ its element is
$$
\big((1\ 2\ 3\ 4\ 5), \ (2\ 1\ 3\ 4\ 5), \ (2\ 3\ 1\ 4\ 5)\big) .
$$
The third automorphism is inner, so the element $(1, 1, g^{-1})$ of $A_5^3$ conjugates $D$ to $\{(t, \tau t \tau^{-1}, t)\}$. The second one is not inner: the first two entries above are not conjugate in $A_5$ (@prop:alt-class-split). So no element of $A_5^3$ conjugates $D$ to the standard diagonal. But the automorphism $(1, c_\tau^{-1}, c_g^{-1})$ of $A_5^3$ does it.

How many full diagonal subgroups has $A_5^3$? We may take $\alpha_1 = 1$, and then $\alpha_2, \alpha_3 \in \operatorname{Aut}(A_5)$ are arbitrary. This gives $120^2 = 14400$ subgroups. By @lem:onan-self-normalizing each has $|A_5^3 : D| = 3600$ conjugates in $A_5^3$. So there are four classes, one for each pair of elements of $\operatorname{Out}(A_5)$.

With the partition $\{1, 3\}$, $\{2\}$ we get other subdirect products, for example $\{(t, u, t) : t, u \in A_5\}$ of order 3600.
:::

::: check chk:onan-subdirect
1. Find all subdirect products of $\mathbb{Z}/4$ and $\mathbb{Z}/6$. How many are there?
2. Let $T$ be a nonabelian simple group. How many blocks has the subgroup $\{(t, u, t, u, u) : t, u \in T\}$ of $T^5$?
3. Is there a subdirect product of $A_5$ and $A_6$ other than $A_5 \times A_6$?
:::
