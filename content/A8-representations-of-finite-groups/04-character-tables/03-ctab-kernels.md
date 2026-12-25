---
title: Kernels and normal subgroups
---

## The kernel of a character

A representation $\rho$ has a kernel $\ker\rho$, a normal subgroup of $G$. The character finds this kernel without the matrices.

::: definition def:ctab-kernel (Kernel of a character)
The **kernel of a character** $\chi$ of $G$ is $\ker\chi = \{g \in G : \chi(g) = \chi(1)\}$. A character is faithful if its kernel is $\{1\}$.
:::

::: lean def:ctab-kernel
:::

::: proposition prop:ctab-kernel (The kernel is read from the row)
Let $\chi$ be the character of a representation $\rho$.

1. $\ker\chi = \ker\rho$. In particular $\ker\chi$ is a normal subgroup, and it is a union of classes.
2. If $\chi = \sum_i a_i\chi_i$ with irreducible characters $\chi_i$ and integers $a_i > 0$, then $\ker\chi = \bigcap_i \ker\chi_i$.
:::

::: proof
1. If $\rho(g) = I$, then $\chi(g) = \operatorname{tr} I = \chi(1)$. Conversely, let $\chi(g) = \chi(1)$. Then $|\chi(g)| = \chi(1)$, so $\rho(g) = cI$ for a scalar $c$ by part 4 of @prop:chor-basic. Taking traces gives $c\chi(1) = \chi(1)$, so $c = 1$ and $\rho(g) = I$. This part is also @exr:chor-kernel.
2. By Maschke's theorem $\rho$ is equivalent to a direct sum of $a_i$ copies of a representation $\rho_i$ with the character $\chi_i$, for each $i$. A block diagonal matrix is $I$ exactly when each block is $I$. So $\ker\rho = \bigcap_i \ker\rho_i$, and part 1 turns this into the claim.
:::

::: lean prop:ctab-kernel
:::

The row of $\chi$ in the table shows the classes where $\chi$ takes the value $\chi(1)$. Their union is $\ker\chi$, and the sum of their sizes is $|\ker\chi|$. For $S_4$, the row $\chi_2 = 2, 0, 2, -1, 0$ takes the value $2$ at the classes of $1$ and of $(1\ 2)(3\ 4)$. So $\ker\chi_2$ has $1 + 3 = 4$ elements. It is the Klein group $V_4$.

## Lifted characters

Let $N$ be a normal subgroup of $G$, and let $\pi: G \to G/N$ be the quotient map. A representation $\sigma$ of $G/N$ gives the representation $\sigma \circ \pi$ of $G$.

::: definition def:ctab-lift (Lift of a character)
The **lift of a character** $\psi$ of $G/N$ to $G$ is the character $\tilde{\chi} = \psi \circ \pi$, with $\tilde{\chi}(g) = \psi(gN)$.
:::

::: lean def:ctab-lift
:::

::: proposition prop:ctab-lift (Lifting is a bijection) {lean="none: the proof needs that a representation of G/N is irreducible exactly when its lift to G is, which is left to a later pass"}
The map $\psi \mapsto \psi \circ \pi$ is a bijection from $\operatorname{Irr}(G/N)$ onto the set of the $\chi \in \operatorname{Irr}(G)$ with $N \subseteq \ker\chi$. It keeps the degrees.
:::

::: proof
For class functions $\psi, \psi'$ of $G/N$, each coset of $N$ has $|N|$ elements, so
$$ \langle \psi \circ \pi, \psi' \circ \pi \rangle_G = \frac{1}{|G|}\sum_{g \in G}\psi(gN)\overline{\psi'(gN)} = \frac{|N|}{|G|}\sum_{gN \in G/N}\psi(gN)\overline{\psi'(gN)} = \langle \psi, \psi' \rangle_{G/N} . $$
So the lifts of the irreducible characters of $G/N$ are orthonormal. They are irreducible by @thm:chor-irreducibility, and distinct. A lift takes the value $\psi(N) = \psi(1)$ on $N$, so its kernel contains $N$. Conversely, let $\chi \in \operatorname{Irr}(G)$ have the representation $\rho$, with $N \subseteq \ker\chi = \ker\rho$. Then $\sigma(gN) = \rho(g)$ is well defined, and it is a representation of $G/N$ with $\sigma \circ \pi = \rho$. Its character $\psi$ lifts to $\chi$, and $\langle \psi, \psi \rangle = \langle \chi, \chi \rangle = 1$, so $\psi$ is irreducible.
:::

So the table of $G/N$ sits inside the table of $G$. Its rows are the rows whose kernels contain $N$. Two classes of $G$ lie in the same class of $G/N$ exactly when these rows agree on them, because different classes of $G/N$ have different columns (Section 4.2). @exr:rgal-lift-s4 lifted the plane of $S_3$ to $S_4$, and that lift is $\chi_2$.

## Normal subgroups from the table

::: theorem thm:ctab-normal-subgroups (Normal subgroups from the table) {lean="none: the proof needs that the kernels of the irreducible characters meet in the trivial subgroup, which rests on the decomposition of the regular representation and is left to a later pass"}
The normal subgroups of $G$ are exactly the intersections $\bigcap_{\chi \in S}\ker\chi$ for the subsets $S \subseteq \operatorname{Irr}(G)$, with the empty intersection equal to $G$.
:::

::: proof
Each $\ker\chi$ is normal, and an intersection of normal subgroups is normal. Conversely, let $N$ be normal. The regular representation of $G/N$ is faithful, since $gN$ moves the basis vector of $N$ unless $gN = N$. Its lift to $G$ has the kernel $N$. By Maschke's theorem its character is a sum of irreducible characters of $G$ with positive coefficients. By @prop:ctab-kernel, $N$ is the intersection of their kernels.
:::

The table gives each kernel as a union of classes, and so it gives every normal subgroup and its order. It also gives which normal subgroups contain which. @fig:ctab-kernels does this for $S_4$.

::: figure fig:ctab-kernels {fig=a8-ctab-kernels width=0.95}
The normal subgroups of $S_4$ from the table. Each character points to its kernel: $1$ to $S_4$, $\operatorname{sgn}$ to $A_4$, $\chi_2$ to $V_4$, and the faithful $\chi_3$ and $\chi_3'$ to $1$. The intersections give nothing new, so $1 \subset V_4 \subset A_4 \subset S_4$ are all the normal subgroups, with the orders $1, 4, 12, 24$.
:::

::: corollary cor:ctab-simple (Simplicity from the table) {lean="none: the proof needs that the kernels of the irreducible characters meet in the trivial subgroup, which rests on the decomposition of the regular representation and is left to a later pass"}
A group $G \ne 1$ is simple exactly when every irreducible character other than $1$ is faithful, that is, when $\chi(g) \ne \chi(1)$ for all $\chi \ne 1$ and all $g \ne 1$.
:::

::: proof
If every $\chi \ne 1$ is faithful, then every intersection of kernels is $1$ or $G$, and @thm:ctab-normal-subgroups leaves only these two normal subgroups. If some $\chi \ne 1$ has $\ker\chi \ne 1$, then $\ker\chi$ is a normal subgroup other than $1$. It is not $G$, since $\chi \ne 1$ and $\langle \chi, 1 \rangle = 0$.
:::

## Center and derived subgroup

Two more subgroups are read from the table. The first uses the columns.

::: proposition prop:ctab-centre (The center from the table) {lean="none: the proof needs that the kernels of the irreducible characters meet in the trivial subgroup, which rests on the decomposition of the regular representation and is left to a later pass"}
An element $g$ lies in $Z(G)$ exactly when $|\chi(g)| = \chi(1)$ for every $\chi \in \operatorname{Irr}(G)$.
:::

::: proof
By part 4 of @prop:chor-basic, $|\chi(g)|^2 \le \chi(1)^2$ for each $\chi$. Sum over $\chi$ and use @thm:ctab-column-orthogonality for both sides:
$$ |C_G(g)| = \sum_\chi |\chi(g)|^2 \le \sum_\chi \chi(1)^2 = |G| . $$
Equality holds exactly when $|\chi(g)| = \chi(1)$ for all $\chi$. It also holds exactly when $C_G(g) = G$, that is, when $g \in Z(G)$.
:::

The center is also the union of the classes of size $1$, and the class sizes come from the columns. The proposition says more: if $g$ is central, then $\rho(g)$ is a scalar for every irreducible $\rho$, which is @cor:rgal-center-scalar.

::: proposition prop:ctab-derived (The derived subgroup from the table) {lean="none: the proof needs that the kernels of the irreducible characters meet in the trivial subgroup, which rests on the decomposition of the regular representation and is left to a later pass"}
The derived subgroup is $G' = \bigcap_{\chi(1) = 1}\ker\chi$, the intersection over the linear characters. The index $|G : G'|$ is the number of linear characters.
:::

::: proof
By @prop:rgal-linear-abelianization, every linear character has $G'$ in its kernel, and lifting is a bijection from the linear characters of $G/G'$ to those of $G$. The group $G/G'$ is abelian, so all its irreducible characters are linear by @thm:rgal-abelian-degree-one, and there are $|G/G'|$ of them by @cor:chor-sum-squares. This proves the count. By @thm:ctab-normal-subgroups for the group $G/G'$ and its normal subgroup $1$, the kernels of the characters $\psi$ of $G/G'$ meet in $1$ (the intersection of all of them is $1$). If $\chi = \psi \circ \pi$, then $\ker\chi = \pi^{-1}(\ker\psi)$. So the kernels of the linear characters of $G$ meet in $\pi^{-1}(1) = G'$.
:::

For $S_4$ the linear characters are $1$ and $\operatorname{sgn}$, so $S_4' = A_4$ and $|S_4 : S_4'| = 2$. The row $\chi_3$ has $|\chi_3(g)| = 3$ only at $g = 1$, so $Z(S_4) = 1$.

::: check chk:ctab-kernels
1. Read the kernel of $\operatorname{sgn} \cdot \chi_2$ in $S_4$ from the table.
2. Which rows of the $S_4$ table are lifts from $S_4/V_4 \cong S_3$?
3. Show that a group with a faithful irreducible character has a cyclic center.
:::
