---
title: Central extensions and the Schur multiplier
---

The group $\mathrm{SL}_2(5)$ has order 120 and the center $\{1, -1\}$. The quotient has order 60, and we will see that it is $A_5$. So $\mathrm{SL}_2(5)$ is a group "over" $A_5$ that is twice as large, but it is not the direct product $A_5 \times \mathbb{Z}/2$. Direct products of $A_5$ with an abelian group can be as large as we like. But suppose that a group over $A_5$ has a central kernel and no abelian quotient other than 1. Can it be three times as large as $A_5$, or one hundred times? The transfer limits such groups.

## Central subgroups inside the derived subgroup

::: definition def:tnsf-central-extension (Central extension) {lean="none: Mathlib has group extensions as GroupExtension, without a name for central ones"}
A **central extension** of a group $G$ is a surjective homomorphism $\pi : E \to G$ whose kernel lies in the center of $E$.
:::

For each abelian group $Z$ the projection $G \times Z \to G$ is a central extension. It tells us nothing new about $G$. In a direct product $Z$ meets the derived subgroup $(G \times Z)' = G' \times 1$ only in 1. The interesting case is the opposite one, when the kernel lies in $E'$.

::: theorem thm:tnsf-stem (Central subgroups in the derived subgroup) {lean="none: not in Mathlib"}
Let $E$ be a finite group, let $Z \le Z(E) \cap E'$, and let $P$ be a Sylow $p$-subgroup of $E$. Then $Z \cap P \le P'$. In particular $p$ does not divide $|Z|$ if $P$ is abelian.
:::

::: proof
Let $V : E \to P/P'$ be the transfer and let $z \in Z \cap P$. Since $z \in E'$, we have $V(z) = P'$. On the other hand $z$ is central in $E$. So each factor $s_j^{-1}z^{r_j}s_j$ in @lem:tnsf-evaluation is $z^{r_j}$, and $V(z) = z^{|E : P|}P'$. Hence $z^{|E : P|} \in P'$. The number $|E : P|$ is prime to $p$, so $z$ is a power of $z^{|E:P|}$ and lies in $P'$.

The group $Z \cap P$ is the Sylow $p$-subgroup of $Z$, because $Z$ is normal in $E$. If $P' = 1$, it is trivial.
:::

For $E = \mathrm{SL}_2(5)$ the Sylow 2-subgroup is $Q_8$, and $Q_8' = \{1, -1\}$ contains the center, as the theorem demands.

## Perfect groups

::: definition def:tnsf-perfect (Perfect group) {lean="none: Mathlib has it as Group.IsPerfect"}
A group $G$ is a **perfect group** if $G = G'$.
:::

Every nonabelian simple group is perfect. A solvable group is perfect only if it is trivial. A homomorphism from a perfect group to an abelian group is trivial, and this makes homomorphisms from perfect groups rigid: two homomorphisms that differ only by central elements are equal. We use this argument several times, so we write it down.

::: lemma lem:tnsf-perfect (Two facts on perfect groups) {lean="none: two short facts, not in Mathlib in this form"}
Let $\pi : E \to G$ be a central extension.

1. Let $D$ be a perfect group, and let $\varphi, \psi : D \to E$ be homomorphisms with $\pi\varphi = \pi\psi$. Then $\varphi = \psi$.
2. Let $G$ be perfect, and let $D \le E$ be a subgroup with $\pi(D) = G$. Then $E' = D'$, and this group is perfect with $\pi(E') = G$. If $E$ is perfect, then $D = E$.
:::

::: proof
*Part 1.* The element $\chi(x) = \varphi(x)\psi(x)^{-1}$ lies in the central subgroup $\ker \pi$ for each $x \in D$. So $\chi(xy) = \varphi(x)\,\chi(y)\,\psi(x)^{-1} = \chi(x)\chi(y)$, and $\chi$ is a homomorphism from $D$ to an abelian group. As $D$ is perfect, $\chi$ is trivial.

*Part 2.* We have $E = DA$ with $A = \ker \pi$ central. A commutator does not change if its entries are multiplied by central elements, so $E' = D'$. This holds for each subgroup $D$ with $\pi(D) = G$. Now $\pi(E') = G' = G$, so we may take $D = E'$, and get $E' = E''$. So $E'$ is perfect. If $E = E'$, then $E = D' \le D$.
:::

## The universal extension

::: definition def:tnsf-universal (Universal central extension and Schur multiplier) {lean="none: not in Mathlib"}
A **universal central extension** of $G$ is a central extension $\pi : \hat G \to G$ such that for each central extension $\varepsilon : E \to G$ there is exactly one homomorphism $\varphi : \hat G \to E$ with $\varepsilon\varphi = \pi$. For a perfect group $G$ the **Schur multiplier** $M(G)$ is the kernel of its universal central extension.
:::

As always with such a definition, two universal central extensions of $G$ are isomorphic by exactly one isomorphism over $G$, that is, one that is compatible with the two maps to $G$. So $M(G)$ is determined up to isomorphism. That it exists is a theorem.

::: theorem thm:tnsf-universal (Universal central extension of a perfect group) {lean="none: not in Mathlib"}
Let $G$ be a perfect group, and let $G \cong F/R$ with a free group $F$ and a normal subgroup $R$ of $F$. Then:

1. $F'/[F, R] \to G$ is a universal central extension of $G$, and its group is perfect. So $M(G) \cong (R \cap F')/[F, R]$.
2. If $\varepsilon : E \to G$ is a central extension with $E$ perfect, then the homomorphism $\hat G \to E$ is surjective, and $\ker \varepsilon$ is a quotient of $M(G)$.
3. If $G$ is finite, then $\hat G$ and $M(G)$ are finite. A prime $p$ divides $|M(G)|$ only if the Sylow $p$-subgroups of $G$ are not cyclic.
:::

::: proof
*Part 1.* Let $\rho : F \to G$ be the given homomorphism with kernel $R$. The group $E_0 = F/[F, R]$ maps onto $G$, with the kernel $R/[F, R]$. This kernel is central in $E_0$, because all commutators of $F$ with $R$ have become trivial. So $E_0 \to G$ is a central extension. By @lem:tnsf-perfect the group $\hat G = E_0' = F'/[F, R]$ is perfect, and it maps onto $G$. The kernel is $(R \cap F')/[F, R]$.

Let $\varepsilon : E \to G$ be a central extension. Since $F$ is free, we can choose an image in $E$ over $\rho(x)$ for each free generator $x$. By @thm:pres-universal this gives a homomorphism $\theta : F \to E$ with $\varepsilon\theta = \rho$. It sends $R$ into the central subgroup $\ker \varepsilon$, so $\theta([F, R]) = 1$. Hence $\theta$ defines a homomorphism $E_0 \to E$ over $G$. Its restriction to $\hat G$ is the homomorphism $\varphi$ that we need. There is only one, by part 1 of @lem:tnsf-perfect.

*Part 2.* The image $D = \varphi(\hat G)$ satisfies $\varepsilon(D) = G$. By part 2 of the lemma $D = E$. An element of $\hat G$ lies over $1 \in G$ exactly when its image in $E$ does. So $\varphi$ maps $M(G)$ onto $\ker \varepsilon$.

*Part 3.* The kernel $M(G)$ is central, and it has the finite index $|G|$ in $\hat G$. By @thm:tnsf-schur the derived subgroup of $\hat G$ is finite. But $\hat G$ is perfect, so $\hat G$ is finite. Let $\hat P$ be a Sylow $p$-subgroup of $\hat G$, and suppose that the Sylow $p$-subgroup of $G$ is cyclic. This group is the image $\hat P/(\hat P \cap M(G))$. A cyclic quotient by a central subgroup means that $\hat P$ is abelian. Now $M(G) \le \hat G'$, and @thm:tnsf-stem says that $p$ does not divide $|M(G)|$.
:::

The right side of @fig:tnsf-cover shows the universal property as a diagram. The formula $(R \cap F')/[F, R]$ makes sense for every group $G$. It is Hopf's formula for the homology group $H_2(G, \mathbb{Z})$, @eq:grss-hopf, and one takes this group as the Schur multiplier of $G$ if $G$ is not perfect. In particular the group does not depend on the choice of $F$ and $R$.

::: figure fig:tnsf-cover {fig=a15-tnsf-cover width=0.95}
Left: the extension $\mathrm{SL}_2(5) \to A_5$. Over each element of $A_5$ lie two matrices $M$ and $-M$. For one element of each of the orders 1, 2, 3 and 5 the numbers are the orders of the element and of its two matrices. Right: the universal property. For each central extension $E$ there is exactly one dashed arrow such that the triangle commutes.
:::

## The multiplier of $A_5$

::: proposition prop:tnsf-a5-cover (The universal central extension of the alternating group on five points) {lean="none: not in Mathlib"}
The group $\mathrm{SL}_2(5)$ is perfect, $\mathrm{SL}_2(5)/\{1, -1\} \cong A_5$, and $\mathrm{SL}_2(5) \to A_5$ is the universal central extension of $A_5$. So $M(A_5)$ has order 2.
:::

::: proof
*$\mathrm{SL}_2(5)$ is perfect.* For $x \in \mathbb{F}_5$ let $u(x) = \begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$, and let $u^-(x)$ be its transpose. These matrices generate $\mathrm{SL}_2(5)$. Indeed, multiplication by them from the left adds a multiple of one row to the other. Take a matrix with first column $(a, c)$. If $c = 0$, then $a \ne 0$, and we add the first row to the second one. So let $c \ne 0$. A multiple of the second row makes $a = 1$, and then a multiple of the first row makes $c = 0$. The determinant is 1, so the matrix is now some $u(x)$.

Let $h$ be the diagonal matrix with the entries $2$ and $2^{-1} = 3$. Then $hu(x)h^{-1} = u(4x)$, and the commutator $[h, u(x)] = u(4x)\,u(x)^{-1} = u(3x)$. So all $u(x)$ are commutators. In the same way $hu^-(x)h^{-1} = u^-(4x)$, because $3 \cdot 3 = 4$ in $\mathbb{F}_5$, and $[h, u^-(x)] = u^-(3x)$. So all generators are commutators, and the group is perfect.

*The quotient.* The group $\mathrm{SL}_2(5)$ has the order $480/4 = 120$ by @prop:syl-gl-order. It acts on the six lines through 0 in $\mathbb{F}_5^2$. A matrix that maps each line to itself is a scalar matrix, and in $\mathrm{SL}_2(5)$ these are $1$ and $-1$. So $\bar G = \mathrm{SL}_2(5)/\{1, -1\}$ is isomorphic to a subgroup of $S_6$ of order 60. It is perfect as a quotient of a perfect group, so the sign is trivial on it, and it lies in $A_6$. Its index there is 6. Let $A_6$ act on the six cosets of $\bar G$. By @thm:alt-an-simple the group $A_6$ is simple, so this homomorphism $A_6 \to S_6$ is injective. Its image has index 2 in $S_6$, so it is normal, and by @cor:alt-normal-sn it is $A_6$. The subgroup $\bar G$ is the stabilizer of the coset $\bar G$, so $\bar G \cong A_5$.

*The multiplier has order at most 2.* Let $\hat G$ be the universal central extension of $A_5$, and let $M$ be its kernel. The Sylow subgroups of $A_5$ for 3 and 5 are cyclic, so $M$ is a 2-group by @thm:tnsf-universal. Hence $M$ lies in a Sylow 2-subgroup $\hat P$ of $\hat G$, and $\hat P/M \cong V_4$. By @thm:tnsf-stem $M \le \hat P'$, and since $V_4$ is abelian, $M = \hat P'$. So all commutators in $\hat P$ are central. Then $[xx', y] = [x, y][x', y]$, and similarly in the second place. Let $x$ and $y$ generate $\hat P$ modulo $M$. It follows that $\hat P'$ is generated by $c = [x, y]$. Moreover $c^2 = [x^2, y] = 1$, because $x^2 \in M$ is central. So $|M| \le 2$.

*Conclusion.* By part 2 of @thm:tnsf-universal there is a surjective homomorphism $\hat G \to \mathrm{SL}_2(5)$ over $A_5$. Since $|\hat G| = 60\,|M| \le 120$, it is an isomorphism.
:::

So the answer to the question at the start is no: twice as large is the limit. If $E \to A_5$ is a central extension with $E$ perfect, then $E$ is $A_5$ or $\mathrm{SL}_2(5)$. A central extension with $E$ not perfect contains one of these two groups as $E'$, by @lem:tnsf-perfect, and it is $E'$ times a central subgroup.

::: check chk:tnsf-multiplier
1. Is $\mathrm{SL}_2(5) \times \mathbb{Z}/3$ perfect? Describe the homomorphism from $\hat G = \mathrm{SL}_2(5)$ to it over $A_5$.
2. Let $G$ be a finite perfect group whose order is not divisible by $p^2$. Can $p$ divide $|M(G)|$?
3. Which element of $\mathrm{SL}_2(5)$ has order 2? Which orders do the elements over a double transposition of $A_5$ have?
:::
