---
title: "Congruence distributive varieties and Jónsson's terms"
---

As in Chapter 8, $x$, $y$ and $z$ are distinct variables. We read a term $t \in T(\{x, y, z\})$ as a term in three variables, in this order. For an algebra $A$ and $a, b, c \in A$ we write $t(a, b, c)$ for $t^A(a, b, c)$. Meets in $\operatorname{Con} A$ are intersections, by @thm:alc-con-algebraic (1).

::: definition def:jns-cd-variety (Congruence distributive variety) {lean="none: Mathlib has DistribLattice at commit fc4f59e577f, but no congruence lattice of an algebra; the tie waits for Math3/A14/Ch09Jonsson.lean"}
An algebra $A$ is *congruence distributive* when $\operatorname{Con} A$ is a distributive lattice (@def:mdi-distributive). A variety $\mathcal{V}$ is a **congruence distributive variety** when each member of $\mathcal{V}$ is congruence distributive.
:::

In every lattice, $x \wedge (y \vee z) \geq (x \wedge y) \vee (x \wedge z)$, since both joinands lie below $x$ and below $y \vee z$. So $A$ is congruence distributive exactly when
$$ \theta \cap (\varphi \vee \psi) \subseteq (\theta \cap \varphi) \vee (\theta \cap \psi) \qquad\text{for all } \theta, \varphi, \psi \in \operatorname{Con} A . $$ {#eq:jns-cd-inclusion}

::: example ex:jns-groups (Groups are not congruence distributive)
Let $V = \{1, u, v, uv\}$ be the Klein four-group. By @exr:alc-group-class, $\operatorname{Con} V$ is isomorphic to the lattice of the normal subgroups of $V$. Since $V$ is abelian, these are all of its subgroups, and they form $M_3$ (@ex:mdi-klein). So $\operatorname{Con} V$ is not distributive, and neither the groups nor the abelian groups form a congruence distributive variety. The same holds for rings: @exr:jns-rings-not-cd gives a ring whose ideals include a copy of $M_3$.
:::

## Majority terms

::: definition def:jns-majority-term (Majority term) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
A term $m \in T(\{x, y, z\})$ is a **majority term** for a class $\mathcal{K}$ when
$$ \mathcal{K} \models m(x, x, y) \approx x, \qquad \mathcal{K} \models m(x, y, x) \approx x, \qquad \mathcal{K} \models m(y, x, x) \approx x . $$ {#eq:jns-majority}
A ternary operation on a set is a *majority operation* when it satisfies these three equations for all elements.
:::

So $m$ returns the value that occurs at least twice among its arguments. By @lem:hsp-renaming the names of the variables do not matter.

::: proposition prop:jns-majority-cd (Majority terms give distributivity) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
1. A variety with a majority term is congruence distributive.
2. The median $m = (x \wedge y) \vee (y \wedge z) \vee (z \wedge x)$ is a majority term for the lattices.
3. The lattices form a congruence distributive variety, and so do the Boolean algebras.
:::

::: proof
(1) Let $m$ be a majority term for $\mathcal{V}$, and let $A \in \mathcal{V}$ and $\theta, \varphi, \psi \in \operatorname{Con} A$. We prove @eq:jns-cd-inclusion. Let $(a, c) \in \theta \cap (\varphi \vee \psi)$. By @eq:alc-join there is a chain $a = b_0, b_1, \dots, b_k = c$ in which each step $(b_{j-1}, b_j)$ lies in $\varphi$ or in $\psi$. Put $e_j = m(a, b_j, c)$. Then $c \mathrel{\theta} a$ and @prop:hsp-term-preserved (2) give
$$ e_j = m(a, b_j, c) \mathrel{\theta} m(a, b_j, a) = a . $$
So all $e_j$ lie in the class of $a$ for $\theta$, and $e_{j-1} \mathrel{\theta} e_j$. The elements $e_{j-1} = m(a, b_{j-1}, c)$ and $e_j = m(a, b_j, c)$ differ only in the middle argument, so $e_{j-1} \mathrel{\varphi} e_j$ when $b_{j-1} \mathrel{\varphi} b_j$, and $e_{j-1} \mathrel{\psi} e_j$ when $b_{j-1} \mathrel{\psi} b_j$. Hence each step from $e_{j-1}$ to $e_j$ lies in $\theta \cap \varphi$ or in $\theta \cap \psi$. Finally $e_0 = m(a, a, c) = a$ and $e_k = m(a, c, c) = c$. So $(a, c) \in (\theta \cap \varphi) \vee (\theta \cap \psi)$.

(2) In each lattice, idempotence, commutativity and absorption give
$$ m(x, x, y) = x \vee (x \wedge y) = x, \quad m(x, y, x) = (x \wedge y) \vee x = x, \quad m(y, x, x) = (y \wedge x) \vee x = x . $$

(3) By (2) and (1) the lattices form a congruence distributive variety. A Boolean algebra is a lattice with more operations, so $m$ is a majority term for the Boolean algebras too.
:::

Burris and Sankappanavar prove part (1) in the same way, and they use the dual median $(x \vee y) \wedge (x \vee z) \wedge (y \vee z)$ for lattices [@burrissankappanavar1981, Chapter II, Theorem 12.3, p. 79]. @exr:jns-median-majority compares the two medians.

## Jónsson's terms

A majority term is one term with three identities. Jónsson found a chain of terms that does the same work for every congruence distributive variety.

::: definition def:jns-jonsson-terms (Jónsson terms) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $n \geq 1$. Terms $t_0, t_1, \dots, t_n \in T(\{x, y, z\})$ are **Jónsson terms** for a class $\mathcal{K}$ when $\mathcal{K}$ satisfies these identities:
$$ \begin{aligned} & t_0 \approx x, \quad t_n \approx z, \quad t_i(x, y, x) \approx x \ (0 \leq i \leq n), \\ & t_i(x, x, y) \approx t_{i+1}(x, x, y) \ (i < n \text{ even}), \quad t_i(x, y, y) \approx t_{i+1}(x, y, y) \ (i < n \text{ odd}) . \end{aligned} $$ {#eq:jns-jonsson-identities}
:::

If $m$ is a majority term, then $x$, $m$, $z$ are Jónsson terms with $n = 2$. Indeed, the identities for $i = 0$ and $i = 1$ read $x \approx m(x, x, y)$ and $m(x, y, y) \approx y$. The identity $t_i(x, y, x) \approx x$ is part of @eq:jns-majority for $i = 1$, and it is trivial for $i = 0, 2$.

For the free algebra $F = F_{\mathcal{V}}(\{x, y, z\})$ of a variety $\mathcal{V}$, put
$$ \eta_{xy} = \operatorname{Cg}^F(\bar{x}, \bar{y}), \qquad \eta_{xz} = \operatorname{Cg}^F(\bar{x}, \bar{z}), \qquad \eta_{yz} = \operatorname{Cg}^F(\bar{y}, \bar{z}) . $$

The plan of the next proof follows Mal'cev's theorem. Distributivity in $F$ puts $(\bar{x}, \bar{z})$ in the join of $\eta_{xz} \cap \eta_{xy}$ and $\eta_{xz} \cap \eta_{yz}$. A chain for this join passes through the classes of terms $t_0, \dots, t_n$. Each step of the chain gives one identity of @eq:jns-jonsson-identities by @lem:mlc-substitution. Conversely, the identities move a chain for $\varphi \vee \psi$ into $\theta$, step by step, as in @prop:jns-majority-cd.

::: theorem thm:jns-jonsson-terms (Jónsson's theorem on terms) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $\mathcal{V}$ be a variety and $F = F_{\mathcal{V}}(\{x, y, z\})$. These are equivalent:

(a) $\mathcal{V}$ is congruence distributive;

(b) $(\bar{x}, \bar{z}) \in (\eta_{xz} \cap \eta_{xy}) \vee (\eta_{xz} \cap \eta_{yz})$ in $\operatorname{Con} F$;

(c) $\mathcal{V}$ has Jónsson terms.
:::

::: proof
(a) $\Rightarrow$ (b). By @thm:hsp-free-universal (1), $F \in \mathsf{SP}(\mathcal{V}) = \mathcal{V}$, so $\operatorname{Con} F$ is distributive. Now $\bar{x} \mathrel{\eta_{xy}} \bar{y} \mathrel{\eta_{yz}} \bar{z}$, so $(\bar{x}, \bar{z}) \in \eta_{xz} \cap (\eta_{xy} \vee \eta_{yz})$. Apply @eq:mdi-d1 in $\operatorname{Con} F$.

(b) $\Rightarrow$ (c). Put $\xi = \eta_{xz} \cap \eta_{xy}$ and $\zeta = \eta_{xz} \cap \eta_{yz}$. By @eq:alc-join there is a chain from $\bar{x}$ to $\bar{z}$ in which each step lies in $\xi$ or in $\zeta$. Two consecutive steps in the same relation merge into one step, by transitivity. A repeated element adds a step in either relation, since $\xi$ and $\zeta$ are reflexive. So there is a chain $\bar{x} = w_0, w_1, \dots, w_n = \bar{z}$ with $n \geq 1$ in which $(w_i, w_{i+1}) \in \xi$ for even $i$ and $(w_i, w_{i+1}) \in \zeta$ for odd $i$. Each element of $F$ is the class of a term, so $w_i = \bar{t}_i$ for some $t_i \in T(\{x, y, z\})$. Take $t_0 = x$ and $t_n = z$.

We read the identities off the chain with @lem:mlc-substitution. Let $i < n$ be even. Then $(\bar{t}_i, \bar{t}_{i+1}) \in \xi \subseteq \eta_{xy}$. The homomorphism that sends $x, y, z$ to $x, x, z$ identifies $x$ and $y$, so $\mathcal{V} \models t_i(x, x, z) \approx t_{i+1}(x, x, z)$. Let $i < n$ be odd. Then $(\bar{t}_i, \bar{t}_{i+1}) \in \zeta \subseteq \eta_{yz}$, and the homomorphism that sends $x, y, z$ to $x, z, z$ gives $\mathcal{V} \models t_i(x, z, z) \approx t_{i+1}(x, z, z)$. Rename $z$ to $y$ in both by @lem:hsp-renaming. Finally each step of the chain lies in $\eta_{xz}$, so $(\bar{x}, \bar{t}_i) \in \eta_{xz}$ for each $i$. The homomorphism that sends $x, y, z$ to $x, y, x$ gives $\mathcal{V} \models x \approx t_i(x, y, x)$.

(c) $\Rightarrow$ (a). Let $t_0, \dots, t_n$ be Jónsson terms for $\mathcal{V}$. Let $A \in \mathcal{V}$, let $\theta, \varphi, \psi \in \operatorname{Con} A$, and put $\rho = (\theta \cap \varphi) \vee (\theta \cap \psi)$. We prove @eq:jns-cd-inclusion. Let $(a, c) \in \theta \cap (\varphi \vee \psi)$, with a chain $a = b_0, \dots, b_k = c$ as in @eq:alc-join. Fix $i$. As in the proof of @prop:jns-majority-cd,
$$ t_i(a, b_j, c) \mathrel{\theta} t_i(a, b_j, a) = a \qquad (0 \leq j \leq k) , $$
and each pair of consecutive elements $t_i(a, b_{j-1}, c)$, $t_i(a, b_j, c)$ lies in $\theta \cap \varphi$ or in $\theta \cap \psi$. So $(t_i(a, a, c), t_i(a, c, c)) \in \rho$ for each $i$.

We show by induction on $i$ that $a \mathrel{\rho} t_i(a, a, c)$ and $a \mathrel{\rho} t_i(a, c, c)$. @fig:jns-jonsson-chain shows the induction. For $i = 0$ both elements are $a$, since $t_0 \approx x$. Let $i < n$ be even. Then $t_{i+1}(a, a, c) = t_i(a, a, c) \mathrel{\rho} a$, and $t_{i+1}(a, c, c) \mathrel{\rho} t_{i+1}(a, a, c)$ by the previous paragraph. For odd $i$ the argument is the same with the two elements exchanged. For $i = n$ we get $a \mathrel{\rho} t_n(a, a, c) = c$, since $t_n \approx z$.
:::

::: figure fig:jns-jonsson-chain {fig=a14-jns-jonsson-chain width=0.85}
The chain in the proof of @thm:jns-jonsson-terms (c) $\Rightarrow$ (a), for $n = 4$. The top row holds $t_i(a, a, c)$ and the bottom row holds $t_i(a, c, c)$. Each vertical step lies in $\rho$. The equalities $t_i(a, a, c) = t_{i+1}(a, a, c)$ for even $i$ join the top row, and $t_i(a, c, c) = t_{i+1}(a, c, c)$ for odd $i$ join the bottom row.
:::

Jónsson proved the theorem in his paper of 1967 on algebras with distributive congruence lattices [@jonsson1967, Theorem 2.1, p. 111]. Burris and Sankappanavar give the same proof [@burrissankappanavar1981, Chapter II, Theorem 12.6, pp. 80-81]. The theorem is a Mal'cev condition in the sense of @def:mlc-condition: the number $n$ of terms grows as the identities get weaker. The free algebra of the lattices on three generators is congruence distributive, and the chain in it has $n = 2$, through the median.

::: check chk:jns-cd-varieties

1. Write out the identities of @eq:jns-jonsson-identities for $n = 3$.
2. Does every two-element algebra have a distributive congruence lattice? Does it follow that $\mathsf{V}(A)$ is congruence distributive for every two-element algebra $A$?
:::
