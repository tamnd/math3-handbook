---
title: Components
---

The group $S_5$ needed the simple group $A_5$, and the group $\mathrm{SL}_2(5) \cdot \langle 2I \rangle$ of order 240 needed $\mathrm{SL}_2(5)$. The second group is not simple, but it is close to $A_5$. We now define this class of groups, look for its members among the subnormal subgroups of $G$, and prove that they cannot disturb each other.

## Quasisimple groups

::: definition def:gfit-quasisimple (Quasisimple group) {lean="none: not in Mathlib"}
A finite group $K$ is a **quasisimple group** if $K = [K, K]$ and $K/Z(K)$ is a simple group.
:::

A group with $K = [K, K]$ is called perfect (@def:tnsf-perfect). The quotient $K/Z(K)$ is then perfect too, so this simple group is not abelian. Each nonabelian simple group is quasisimple, with center $1$. By @prop:tnsf-a5-cover the group $\mathrm{SL}_2(5)$ is perfect and $\mathrm{SL}_2(5)/\{\pm I\} \cong A_5$. A central element of $\mathrm{SL}_2(5)$ has a central image in $A_5$, so the center is $\{\pm I\}$, and $\mathrm{SL}_2(5)$ is quasisimple. In the language of Section 4.8, a quasisimple group is a perfect central extension of a nonabelian simple group.

Both conditions are needed. The group $S_5$ has center $1$ but is not perfect. The group $\mathrm{GL}_2(5)$ modulo its center is $S_5$. A perfect group can have a large solvable part, as the group of all maps $v \mapsto Av + b$ of $\mathbb{F}_5^2$ with $A \in \mathrm{SL}_2(5)$ shows. Its center is $1$, and it is not simple.

::: lemma lem:gfit-quasisimple (Subgroups and quotients) {lean="none: Mathlib has no quasisimple groups"}
Let $K$ be a quasisimple group.

1. If $U$ is a subnormal subgroup of $K$ and $U \ne K$, then $U \le Z(K)$.
2. If $N$ is a normal subgroup of $K$ and $N \ne K$, then $K/N$ is quasisimple.
:::

::: proof
*Part 1.* The group $U$ lies in a proper normal subgroup $N$ of $K$, so it is enough to show $N \le Z(K)$. Let $Z = Z(K)$. The image $NZ/Z$ is normal in the simple group $K/Z$. If it is $K/Z$, then $K = NZ$ and $K = [K, K] = [NZ, NZ] = [N, N] \le N$, which is false. So $NZ = Z$.

*Part 2.* By part 1 we have $N \le Z$. The quotient $K/N$ is perfect and not $1$, so it is not abelian. The preimage of $Z(K/N)$ is a proper normal subgroup of $K$, so it lies in $Z$ by part 1. It also contains $Z$. Hence $Z(K/N) = Z/N$, and the quotient by it is $K/Z$, a simple group.
:::

## Components and the layer

::: definition def:gfit-component (Component) {lean="none: not in Mathlib"}
Let $G$ be a finite group. A subnormal quasisimple subgroup of $G$ is a **component of the group** $G$, or a *component* of $G$ for short.
:::

The two factors of $A_5 \times A_5$ are components. In $A_5 \wr \mathbb{Z}/2$ they are still components, but they are not normal, because the element of order 2 exchanges them. In general an automorphism of $G$ maps components to components. So $G$ permutes its components by conjugation. A solvable group has no components, since a perfect group different from $1$ is not solvable.

A minimal normal subgroup $N$ of $G$ that is not abelian also gives components. By @thm:prim-minimal-normal it is a product $T_1 \times \dots \times T_k$ of simple groups. Each $T_i$ is normal in $N$, so it is subnormal in $G$ and it is a component. The next lemma finds components when the simple groups appear only after a central quotient. We need it twice in Section 7.5.

::: lemma lem:gfit-lift (Components above a central subgroup) {lean="none: Mathlib has no quasisimple groups"}
Let $D$ be a subnormal subgroup of a finite group $G$, and let $Z \le Z(D)$. Let $L/Z$ be a normal subgroup of $D/Z$ that is a nonabelian simple group. Then $[L, L]$ is a component of $G$, and $L = [L, L]Z$.
:::

::: proof
Let $K = [L, L]$. The image of $K$ in $L/Z$ is the derived subgroup of $L/Z$, which is all of $L/Z$. So $L = KZ$. Since $Z$ is central in $L$, we get $K = [KZ, KZ] = [K, K]$, and $K$ is perfect.

The group $K/(K \cap Z)$ is isomorphic to $L/Z$, so it is simple and not abelian. Its center is $1$. The image of $Z(K)$ lies in this center, so $Z(K) \le K \cap Z$. In the other direction $K \cap Z$ is central in $K$. Hence $K/Z(K)$ is simple, and $K$ is quasisimple.

The group $K$ is characteristic in $L$, and $L$ is normal in $D$. So $K$ is normal in $D$, and $K$ is subnormal in $G$.
:::

The main fact on components says that a component either lies in a subnormal subgroup or commutes with it. There is nothing between.

::: theorem thm:gfit-layer (Components and the layer) {lean="none: Mathlib has no components of groups"}
Let $G$ be a finite group.

1. Let $K$ be a component and $U$ a subnormal subgroup of $G$. Then $K \le U$ or $[K, U] = 1$.
2. Two different components of $G$ commute with each other.
3. Let $K_1, \dots, K_n$ be all components of $G$ and $E = \langle K_1, \dots, K_n \rangle$. Then $E = K_1K_2 \cdots K_n$ is a perfect normal subgroup of $G$, and $Z(E) = Z(K_1) \cdots Z(K_n)$. The quotient $E/Z(E)$ is the direct product of the nonabelian simple groups $K_iZ(E)/Z(E) \cong K_i/Z(K_i)$.
:::

For part 1 the plan is an induction on $|G|$. We put $K$ and $U$ into proper normal subgroups $N$ and $M$ of $G$. In $N$ and in $M$ the induction hypothesis applies. The remaining case is that $K$ commutes with $N \cap M$ but we do not know it for $M$. There the three subgroups lemma helps, because $K$ is perfect.

::: proof
*Part 1.* We use induction on $|G|$ and assume $K \not\le U$. Then $U \ne G$.

If $K = G$, then $U$ is a proper subnormal subgroup of the quasisimple group $K$. So $U \le Z(K)$ by @lem:gfit-quasisimple, and $[K, U] = 1$.

Let $K \ne G$. Then $K$ lies in a proper normal subgroup $N$ of $G$, and $U$ lies in a proper normal subgroup $M$ of $G$. The group $K$ is a component of $N$, and $U$ is subnormal in $M$. If $K \le M$, then $K$ is a component of $M$. The induction hypothesis for $M$ gives $[K, U] = 1$.

Suppose that $K \not\le M$. The group $N \cap M$ is normal in $N$ and does not contain $K$. The induction hypothesis for $N$ gives $[K, N \cap M] = 1$. Both $N$ and $M$ are normal in $G$, so $[M, K] \le M \cap N$. Hence
$$
[[M, K], K] = 1 \quad \text{and} \quad [[K, M], K] = 1 ,
$$ {#eq:gfit-three}
because $[K, M] = [M, K]$. By @lem:pgrp-three-subgroups also $[[K, K], M] = 1$. As $K$ is perfect, $[K, M] = 1$. Since $U \le M$, we get $[K, U] = 1$.

*Part 2.* Let $K \ne L$ be components. If $K \le L$, then $K$ is a proper subnormal subgroup of $L$. By @lem:gfit-quasisimple it lies in $Z(L)$ and is abelian. This is false for a quasisimple group. So $K \not\le L$, and $[K, L] = 1$ by part 1.

*Part 3.* The factors $K_i$ commute, so their product in any order is the group $E$. It is perfect, because $[E, E]$ contains each $[K_i, K_i] = K_i$. It is normal, because $G$ permutes the components. If there are no components, then $E = 1$, and part 3 is clear.

Let $Z = Z(K_1) \cdots Z(K_n)$. An element of $Z(K_i)$ commutes with $K_i$ and with all other $K_j$, so $Z \le Z(E)$. An element of $K_i \cap Z$ is central in $K_i$, so $K_i \cap Z = Z(K_i)$. Thus the image $\bar{K}_i$ of $K_i$ in $E/Z$ is isomorphic to $K_i/Z(K_i)$, a nonabelian simple group. The group $\bar{K}_i$ commutes with the product of the other images. So the intersection of $\bar{K}_i$ with this product is central in $\bar{K}_i$, and it is $1$. By @thm:sdp-internal-direct $E/Z$ is the direct product of the $\bar{K}_i$. The center of $E/Z$ is the product of the centers of the $\bar{K}_i$, which is $1$. So $Z(E) \le Z$, and $Z(E) = Z$.
:::

The proof of part 1 uses "perfect" twice: for $K = G$ and in @eq:gfit-three. A subnormal subgroup of prime order shows that this is needed. In $D_4$ the subgroup $\langle s \rangle$ does not lie in $\langle r \rangle$, and it does not commute with it.

The subgroup $E$ of part 3 is called the **layer of the group** $G$, and we write $E(G)$.

::: example ex:gfit-two-sl25 (Two components with a common center)
Let $G$ be the group of all maps $X \mapsto AXB^{-1}$ of the set $\mathrm{SL}_2(5)$ to itself, with $A, B \in \mathrm{SL}_2(5)$. The pair $(A, B)$ gives the identity only if $AB^{-1} = I$ (take $X = I$) and $A$ commutes with every $X$. So the kernel of $\mathrm{SL}_2(5) \times \mathrm{SL}_2(5) \to G$ consists of $(I, I)$ and $(-I, -I)$. Hence $|G| = 120^2/2 = 7200$.

The left multiplications form a normal subgroup $K_1 \cong \mathrm{SL}_2(5)$, and the right ones a normal subgroup $K_2 \cong \mathrm{SL}_2(5)$. They are components, and $G = K_1K_2 = E(G)$. The map $X \mapsto -X$ lies in both, so $K_1 \cap K_2$ has order 2. It is the center of $G$, and $G/Z(G) \cong A_5 \times A_5$. So the layer is not always the direct product of the components, see @fig:gfit-components.
:::

::: figure fig:gfit-components {fig=a15-gfit-components width=0.8}
The group of order 7200 with two components $K_1$ and $K_2$, both isomorphic to $\mathrm{SL}_2(5)$. They share the center $Z$ of order 2. Modulo $Z$ they become the two direct factors of $A_5 \times A_5$.
:::

The subgroup $F(G)$ is normal, and a component is not nilpotent. So part 1 of the theorem with $U = F(G)$ gives
$$
[E(G), F(G)] = 1 .
$$ {#eq:gfit-ef}

::: check chk:gfit-components
1. How many components does $S_5 \times S_5$ have, and what is the order of its layer?
2. Is $\mathrm{SL}_2(3)$ quasisimple? Give the condition that decides.
3. Let $K$ be a component of $G$ and let $N$ be a solvable normal subgroup. Why does $K$ commute with $N$?
:::
