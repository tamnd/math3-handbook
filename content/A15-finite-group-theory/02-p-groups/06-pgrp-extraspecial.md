---
title: Extraspecial groups
---

The nonabelian groups of order $p^3$ are the smallest $p$-groups that are not abelian. In this section we glue copies of them together along their centers. The result is a family of groups for which linear algebra gives a complete answer.

## Central products

::: definition def:pgrp-central-product (Central product) {lean="none: not in Mathlib"}
A group $G$ is the **central product** of its subgroups $H$ and $K$ if $G = HK$ and each element of $H$ commutes with each element of $K$. If $H$ and $K$ are $p$-groups with centers of order $p$, let $H \circ K$ be the quotient of $H \times K$ by the subgroup of all $(z, \varphi(z)^{-1})$, where $\varphi : Z(H) \to Z(K)$ is an isomorphism.
:::

In a central product the group $H \cap K$ is central. In $H \circ K$ the two centers are glued to one subgroup of order $p$, so $|H \circ K| = |H||K|/p$. The images of $H$ and $K$ are isomorphic to $H$ and $K$, and $H \circ K$ is their central product. For $p = 2$ there is only one choice of $\varphi$. For the groups below the choice does not matter either, by @thm:pgrp-extraspecial.

::: definition def:pgrp-extraspecial (Extraspecial group) {lean="none: not in Mathlib"}
A $p$-group $P$ is an **extraspecial group** if $|Z(P)| = p$ and $P/Z(P)$ is an elementary abelian group with more than one element.
:::

Then $P$ is not abelian, and $1 \ne P' \le Z(P)$. So $P' = Z(P)$. Also $\Phi(P) = P'P^p \le Z(P)$, and we get $P' = Z(P) = \Phi(P)$. Every nonabelian group of order $p^3$ is extraspecial (@exr:pgrp-order-p-cubed). If $H$ and $K$ are extraspecial, then so is $H \circ K$. Indeed, the class of $(h, k)$ is central only if $h$ and $k$ are central, and the quotient by the center is $H/Z(H) \times K/Z(K)$.

## Commutators and powers as forms

Let $P$ be extraspecial, let $z$ generate $Z(P)$, and write $V = P/Z(P)$ for the quotient, as a vector space over $\mathbb{F}_p$. We write its elements as $\bar x$, and we add them.

::: lemma lem:pgrp-commutator-form (The forms of an extraspecial group) {lean="none: not in Mathlib"}
Let $P$ be an extraspecial $p$-group.

1. The formula $[x, y] = z^{\beta(\bar x, \bar y)}$ defines a symplectic form $\beta$ on $V$, that is, an alternating form with $\beta(v, \cdot) \ne 0$ for each $v \ne 0$. So $\dim V = 2n$ is even, and $|P| = p^{1 + 2n}$.
2. If $p$ is odd, then $x^p = z^{\lambda(\bar x)}$ defines a linear form $\lambda$ on $V$.
3. If $p = 2$, then $x^2 = z^{q(\bar x)}$ defines a quadratic form $q$ on $V$ with $q(v + w) = q(v) + q(w) + \beta(v, w)$.
:::

::: proof
1. A commutator does not change when we multiply $x$ or $y$ by a central element, so $\beta$ is well defined. It is additive in both arguments by @lem:pgrp-commutator-rules, since commutators are central, and $\beta(v, v) = 0$. If $\beta(\bar x, \cdot) = 0$, then $x$ is central and $\bar x = 0$. The dimension is even by @thm:form-symplectic-basis.

2. and 3. Since $V$ is elementary abelian, $x^p$ lies in $Z(P)$. For $c \in Z(P)$ we have $(xc)^p = x^p$. By @prop:pgrp-class-two $(xy)^p = x^py^p[y, x]^{p(p-1)/2}$. For odd $p$ the last factor is 1. For $p = 2$ it is $[y, x] = [x, y]$.
:::

We now have a dictionary between the group and a space with a form. Two elements commute if and only if their classes are orthogonal for $\beta$. A subgroup that contains $Z(P)$ is abelian if and only if its image is a subspace on which $\beta$ is zero. @fig:pgrp-commutator-form shows the two groups of order 32 in this way.

::: figure fig:pgrp-commutator-form {fig=a15-pgrp-commutator-form width=1}
The two extraspecial groups of order 32. The 15 points are the nonzero vectors of $V = \mathbb{F}_2^4$. Two classes commute if and only if their points lie on one of the 15 lines, and some lines are drawn as arcs. A point is filled if $q = 0$, so if the two elements in its class have order 2. Left: $D_4 \circ D_4$ with nine filled points, on six thick lines. Right: $D_4 \circ Q_8$ with five filled points, and no two of them commute.
:::

## Two groups for each order

::: theorem thm:pgrp-extraspecial (Classification of the extraspecial groups) {lean="none: not in Mathlib"}
For each prime $p$ and each $n \ge 1$ there are, up to isomorphism, exactly two extraspecial groups of order $p^{1+2n}$. Each of them is a central product of $n$ nonabelian groups of order $p^3$.

1. If $p$ is odd, one group has exponent $p$ and the other one has exponent $p^2$.
2. If $p = 2$, one group is $D_4 \circ \dots \circ D_4$ with $n$ factors, and $x^2 = 1$ has $2^{2n} + 2^n$ solutions in it. The other one is $D_4 \circ \dots \circ D_4 \circ Q_8$ with $n - 1$ factors $D_4$, and $x^2 = 1$ has $2^{2n} - 2^n$ solutions in it.
:::

One writes $p_+^{1+2n}$ and $p_-^{1+2n}$ for the two groups, in the order of the theorem.

::: proof
The plan is to choose a symplectic basis of $V$ on which the $p$-th powers take prescribed values. Such values determine the group.

*The values determine the group.* Let $\bar x_1, \bar y_1, \dots, \bar x_n, \bar y_n$ be a symplectic basis of $V$, so that $[x_i, y_i] = z$ and all other pairs of these elements commute. Let $x_i^p = z^{a_i}$ and $y_i^p = z^{b_i}$. Let $E$ be the group with generators $x_i, y_i, z$, these relations, $z^p = 1$, and the relations that $z$ commutes with all generators. In $E$ every element can be written as $x_1^{i_1}y_1^{j_1} \cdots x_n^{i_n}y_n^{j_n}z^k$ with exponents between 0 and $p - 1$. So $|E| \le p^{1 + 2n}$. By @thm:pres-dyck there is a homomorphism from $E$ onto $P$, and it is an isomorphism. So two extraspecial groups with the same numbers $a_i, b_i$ are isomorphic. Moreover, $P$ is the central product of the groups $\langle x_i, y_i \rangle$, and each of them has order $p^3$ and is not abelian.

*Odd $p$.* If $\lambda = 0$, then all $a_i$ and $b_i$ are 0, and $P$ has exponent $p$. Suppose that $\lambda \ne 0$. The map $v \mapsto \beta(v, \cdot)$ from $V$ to its dual space is injective, so it is bijective, and $\lambda = \beta(v, \cdot)$ for some $v \ne 0$. Choose $w$ with $\beta(v, w) = 1$. Then $V$ is the direct sum of $\langle v, w \rangle$ and its orthogonal space. So $v, w$ and a symplectic basis of the orthogonal space form a symplectic basis of $V$. The values of $\lambda$ on it are $\lambda(w) = 1$ and 0 for all others. So there is at most one group with $\lambda \ne 0$, and it has exponent $p^2$.

Both groups exist. In $U_3(\mathbb{F}_p)$ the power map is 0, since $(a, b, c)^p = 1$ by @prop:pgrp-class-two. The group $M_{p^3}$ of @eq:pgrp-modular has exponent $p^2$. So $U_3(\mathbb{F}_p) \circ \dots \circ U_3(\mathbb{F}_p)$ and $M_{p^3} \circ U_3(\mathbb{F}_p) \circ \dots \circ U_3(\mathbb{F}_p)$ are the two groups.

*The prime 2, at most two groups.* Let $W$ be a plane with a basis $v, w$ and $\beta(v, w) = 1$. Then $q(v + w) = q(v) + q(w) + 1$. So among the three nonzero vectors of $W$ either one has the value 1, or all three do. In the first case we can choose the basis with $q(v) = q(w) = 0$ and call $W$ a $D$-plane. In the second case all values are 1, and we call $W$ a $Q$-plane. For example, $V$ is a $D$-plane for $D_4$ and a $Q$-plane for $Q_8$.

The space $V$ is an orthogonal sum of $n$ planes. Suppose that two of them are $Q$-planes, with the bases $v_1, w_1$ and $v_2, w_2$. Their sum is also the orthogonal sum of
$$
\langle v_1 + v_2, \ w_1 \rangle \quad \text{and} \quad \langle v_2, \ w_1 + w_2 \rangle .
$$
Indeed, $\beta(v_1 + v_2, w_1 + w_2) = 1 + 1 = 0$, and the other three products between the two planes are 0. We have $q(v_1 + v_2) = 1 + 1 = 0$ and $q(w_1 + w_2) = 0$. So both new planes are $D$-planes. In this way we can replace the $Q$-planes in pairs until at most one is left. By the first step there are at most two groups. They are the two products in the theorem, since the sum of the spaces belongs to the central product.

*The prime 2, the count.* Let $S(V) = \sum_{v \in V} (-1)^{q(v)}$. For an orthogonal sum $S(V_1 \oplus V_2) = S(V_1)S(V_2)$. A $D$-plane has $S = 3 - 1 = 2$, and a $Q$-plane has $S = 1 - 3 = -2$. So $S(V) = 2^n$ if there is no $Q$-plane, and $S(V) = -2^n$ if there is one. The number of $v$ with $q(v) = 0$ is $\frac12(2^{2n} + S(V))$. Each such $v$ is the class of two elements $x$, and both have $x^2 = 1$. So the number of solutions is $2^{2n} + S(V)$. It is different for the two groups, so they are not isomorphic.
:::

::: example ex:pgrp-central-products (Order 32)
The proof shows that $Q_8 \circ Q_8 \cong D_4 \circ D_4$. In both groups $x^2 = 1$ has $16 + 4 = 20$ solutions, so there are 19 elements of order 2 and 12 of order 4. In $D_4 \circ Q_8$ it has $16 - 4 = 12$ solutions, so there are 11 elements of order 2 and 20 of order 4.

The isomorphism is easy to find from the planes. Let $i, j$ generate the first factor of $Q_8 \circ Q_8$, and let $i', j'$ generate the second one. Then $(ii')^2 = i^2i'^2 = z^2 = 1$. The elements $ii'$ and $j$ generate a group $D_4$, the elements $i'$ and $jj'$ generate another one, and the two groups commute.
:::

::: example ex:pgrp-pauli (The Pauli matrices)
Let $X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $Y = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$. Then $X^2 = Y^2 = 1$ and $XY = -YX$, so $X$ and $Y$ generate a group isomorphic to $D_4$ with the center $\{1, -1\}$. In physics the second matrix is called $Z$, and the name $Y$ is used for $iXZ$. Take $n$ tensor factors, and let $X_i$ and $Y_i$ act in the $i$-th factor. These $2n$ matrices of size $2^n$ generate the group $2_+^{1+2n}$. In quantum computing a product of such matrices describes an error on $n$ quantum bits. The form $\beta$ decides if two errors commute.
:::

The example gives a representation of degree $2^n$. By @exr:pgrp-extraspecial-characters every irreducible character of an extraspecial group of order $p^{1+2n}$ has degree 1 or $p^n$. Extraspecial groups also occur as centralizers. In the simple group $\mathrm{GL}_3(2)$ of order 168 there are 21 involutions, all conjugate, so the centralizer of each one has order 8. It is a Sylow 2-subgroup, so it is conjugate to the group $U_3(\mathbb{F}_2)$ of unitriangular matrices, which is isomorphic to $D_4$.

::: check chk:pgrp-extraspecial
1. Show that an abelian subgroup of an extraspecial group of order $p^{1+2n}$ has order at most $p^{1+n}$.
2. Is $M_{27} \circ M_{27}$ isomorphic to $M_{27} \circ U_3(\mathbb{F}_3)$?
3. How many elements of order 2 has the group $2_-^{1+6}$?
:::
