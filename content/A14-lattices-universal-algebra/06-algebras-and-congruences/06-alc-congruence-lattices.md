---
title: Congruence lattices
---

The equivalence relations on a set $A$ form a closure system on $A^2$, so they form a complete lattice $\operatorname{Eq}(A)$ with intersections as meets. For relations $\theta$ and $\varphi$ we write $\theta \circ \varphi$ for the set of the pairs $(a, c)$ with $a \mathrel{\theta} b \mathrel{\varphi} c$ for some $b$, first $\theta$ and then $\varphi$. The join of a family $(\theta_i)_{i \in I}$ in $\operatorname{Eq}(A)$ is the set of the pairs joined by finite chains
$$ a = z_0 \mathrel{\theta_{i_1}} z_1 \mathrel{\theta_{i_2}} z_2 \cdots \mathrel{\theta_{i_k}} z_k = b . $$ {#eq:alc-join}
This set is an equivalence relation, and it lies in each equivalence relation that contains all $\theta_i$. Chapter 1 gives this argument for partitions (@ex:ltc-partitions) and for two relations (@exr:ltc-equivalence-relations).

The **congruence lattice** of an algebra $A$ is $\operatorname{Con} A$, ordered by inclusion. @fig:alc-con-lattices shows five small cases.

In the panel for $M_3$, the lattice $\operatorname{Con} M_3$ is $\{\Delta, \nabla\}$, as @exr:alc-m3 asks you to show. So the quotients of $M_3$ are $M_3/\Delta \cong M_3$ and the lattice $M_3/\nabla$ with one element.

::: theorem thm:alc-con-algebraic (Congruence lattices are algebraic) {lean="none: Mathlib has the complete lattice of Con M for types with a multiplication at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $A$ be an algebra.

1. $\operatorname{Con} A$ is a complete sublattice of $\operatorname{Eq}(A)$. Its meets are intersections, and the chains of @eq:alc-join give its joins.
2. $\operatorname{Cg}^A$ is an algebraic closure operator on $A^2$, and $\operatorname{Con} A$ is an algebraic lattice.
3. The compact elements of $\operatorname{Con} A$ are the $\operatorname{Cg}^A(X)$ with $X$ finite. Each of them is a finite join of principal congruences.
:::

::: proof
(1) Meets are intersections by @sec:alc-congruences. Let $\theta_i \in \operatorname{Con} A$, and let $\rho$ be their join in $\operatorname{Eq}(A)$. Let $s$ be a basic translation and $(a, b) \in \rho$, with a chain as in @eq:alc-join. Then $s(z_0), \dots, s(z_k)$ is a chain from $s(a)$ to $s(b)$, since $z_{j-1} \mathrel{\theta_{i_j}} z_j$ gives $s(z_{j-1}) \mathrel{\theta_{i_j}} s(z_j)$. By @lem:alc-one-place, $\rho$ is a congruence. It is the least equivalence relation above all $\theta_i$, so it is also their join in $\operatorname{Con} A$.

(2) The closure operator of the closure system $\operatorname{Con} A$ is $\operatorname{Cg}^A$. Fix $X \subseteq A^2$, and let $U$ be the union of the $\operatorname{Cg}(Y)$ with $Y \subseteq X$ finite. For finite $Y$ and $Y'$, both $\operatorname{Cg}(Y)$ and $\operatorname{Cg}(Y')$ lie in $\operatorname{Cg}(Y \cup Y')$. So any finitely many pairs of $U$ lie in one $\operatorname{Cg}(Y)$. $U$ is reflexive, since $\Delta_A \subseteq \operatorname{Cg}(\varnothing) \subseteq U$. It is symmetric, since each pair of $U$ lies in a symmetric $\operatorname{Cg}(Y)$. It is transitive, since $(a, b)$ and $(b, c)$ in $U$ lie in one $\operatorname{Cg}(Y)$, which then contains $(a, c)$. It is compatible, since $(a_1, b_1), \dots, (a_n, b_n)$ in $U$ lie in one $\operatorname{Cg}(Y)$, which then contains the pair of @eq:alc-compatible. So $U$ is a congruence. It contains $X$ and lies in $\operatorname{Cg}(X)$. So $U = \operatorname{Cg}(X)$, which is @eq:ltc-algebraic. Now @thm:ltc-algebraic-lattice says that $\operatorname{Con} A$ is algebraic, with the compact elements of (3).

(3) For finite $X$, both $\operatorname{Cg}(X)$ and $\bigvee_{(a, b) \in X} \operatorname{Cg}(a, b)$ are the least congruence that contains $X$.
:::

Every algebraic lattice arises in this way.

::: theorem thm:alc-gratzer-schmidt (Grätzer and Schmidt) {lean="none: Mathlib has no form of this theorem at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
For each algebraic lattice $L$ there is an algebra $A$ with $L \cong \operatorname{Con} A$.
:::

This is the **Grätzer-Schmidt theorem**. Burris and Sankappanavar state it and credit it to Grätzer and Schmidt in 1963 [@burrissankappanavar1981, Chapter II, Section 5, p. 39]. This book does not prove it.

The theorem gives no bound on the size of $A$, even when $L$ is finite.

::: remark rem:alc-flrp (The finite lattice representation problem)
Is each finite lattice isomorphic to $\operatorname{Con} A$ for a finite algebra $A$? This is the **finite lattice representation problem**. On 2026-12-29 this book found no refereed paper that settles it. A preprint of OpenAI of 24 September 2026 claims that the answer is no [@openai2026flrp]. The preprint is not refereed. No proof in this book uses the claim or its negation.
:::

The next theorem moves the problem into finite group theory. For subgroups $H \subseteq K$ of a group, the subgroups between $H$ and $K$ form an interval of the lattice of subgroups (@def:cos-subgroup-lattice).

::: theorem thm:alc-palfy-pudlak (Pálfy and Pudlák) {lean="none: Mathlib has no form of this theorem at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
These are equivalent:

1. each finite lattice is isomorphic to $\operatorname{Con} A$ for a finite algebra $A$;
2. each finite lattice is isomorphic to an interval in the lattice of the subgroups of a finite group.
:::

DeMeo states this theorem and credits it to Pálfy and Pudlák in 1980 [@demeo2012, Theorem 5.2.1, p. 40]. This book does not prove it.

::: figure fig:alc-con-lattices {fig=a14-alc-con-lattices width=0.95}
The congruence lattices of five small lattices: $\operatorname{Con} \mathbf{2} \cong \mathbf{2}$, $\operatorname{Con} \mathbf{3} \cong \mathbf{2} \times \mathbf{2}$, $\operatorname{Con}(\mathbf{2} \times \mathbf{2}) \cong \mathbf{2} \times \mathbf{2}$, $\operatorname{Con} N_5$ with five elements, and $\operatorname{Con} M_3 \cong \mathbf{2}$.
:::

::: check chk:alc-congruence-lattices

1. In $\operatorname{Eq}(\{1, 2, 3, 4\})$, find the join of the relations with the classes $\{1, 2\}, \{3\}, \{4\}$ and $\{1\}, \{2, 3\}, \{4\}$.
2. Is $\operatorname{Con} N_5$ distributive? Is it modular?
:::
