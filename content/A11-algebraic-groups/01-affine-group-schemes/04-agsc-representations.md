---
title: Representations and stabilizers
---

Each representation of finite dimension sits inside copies of the regular representation, and each closed subgroup scheme is the stabilizer of a subspace.

## Comodules and the regular representation

By @thm:tnag-comodules a representation of $G$ on $V$ is a right comodule $\rho \colon V \to V \otimes A$, and $g \in G(R)$ acts by $(\mathrm{id} \otimes g)\rho$ (@eq:tnag-action). By @thm:rphf-finiteness each element of a comodule lies in a subcomodule of finite dimension. The *regular representation* is $A$ with $\rho = \Delta$; there $g$ acts by $\rho_g$, and $\rho_g\rho_h = \rho_{gh}$, since $(\rho_g\rho_h f)(x) = f(xgh)$.

::: proposition prop:agsc-regular (Embedding in the regular representation) {lean="none: Mathlib has no regular comodule embedding"}
Let $V$ be a representation of $G$ of finite dimension $m$, with the coaction $\rho$. Let $\xi_1, \dots, \xi_m$ be a basis of $V^*$, and put
$$ \psi(v) = \big( (\xi_1 \otimes \mathrm{id})\rho(v), \dots, (\xi_m \otimes \mathrm{id})\rho(v) \big) \in A^m . $$
Then $\psi$ is an injective map of representations from $V$ to the direct sum $A^m$ of $m$ copies of the regular representation.
:::

::: proof
Let $e_1, \dots, e_m$ be the basis of $V$ dual to the $\xi_i$, and write $\rho(e_j) = \sum_i e_i \otimes c_{ij}$ with $c_{ij} \in A$. Then $\psi(e_j) = (c_{1j}, \dots, c_{mj})$. Coassociativity, $(\rho \otimes \mathrm{id})\rho = (\mathrm{id} \otimes \Delta)\rho$, applied to $e_j$ gives
$$ \sum_{i, l} e_i \otimes c_{il} \otimes c_{lj} = \sum_i e_i \otimes \Delta(c_{ij}) , \quad \text{so} \quad \Delta(c_{ij}) = \sum_l c_{il} \otimes c_{lj} . $$
The coaction of $A^m$ is $\Delta$ in each coordinate. So
$$ (\psi \otimes \mathrm{id})\rho(e_j) = \sum_l \psi(e_l) \otimes c_{lj} = \Big( \sum_l c_{il} \otimes c_{lj} \Big)_i = \big(\Delta(c_{ij})\big)_i , $$
which is the coaction of $A^m$ applied to $\psi(e_j)$. So $\psi$ is a map of comodules, and by part 2 of @thm:tnag-comodules a map of representations. The counit law $(\mathrm{id} \otimes \varepsilon)\rho = \mathrm{id}$ gives $\varepsilon(c_{ij}) = \delta_{ij}$. So $\varepsilon$ applied to the coordinates of $\psi(v)$ gives $(\xi_1(v), \dots, \xi_m(v))$, and $\psi(v) = 0$ implies $v = 0$.
:::

By @thm:tnag-algebraic an algebraic group scheme has a faithful representation of finite dimension, so it is a closed subgroup scheme of some $\mathrm{GL}_m$.

## Stabilizers

For a representation $V$ and a subspace $W$, the $g \in G(R)$ with $g(W \otimes R) = W \otimes R$ form the *stabilizer* of $W$. For example, in $\mathrm{SL}_2$ the space $V = kc + kd$ is stable under $\Delta$ by @ex:agsc-sl2-hopf, and $\rho_g(c \otimes 1) = c \otimes a(g) + d \otimes c(g)$. So the stabilizer of $kc$ is the upper triangular group $V((c))$, since $a(g)d(g) = 1$ when $c(g) = 0$. We follow the proof of [@milne2015a, Theorem 4.19].

::: proposition prop:agsc-stabilizer (Closed subgroups are stabilizers) {lean="none: Mathlib has no closed subgroup schemes"}
Let $G$ be an algebraic group scheme with $A = \mathcal{O}(G)$, and $H$ a closed subgroup scheme with the ideal $I_H$.

1. There is a subspace $V \subseteq A$ of finite dimension with $\Delta(V) \subseteq V \otimes A$ that contains a set of generators of the ideal $I_H$.
2. Let $V$ be as in part 1 and $W = V \cap I_H$. Then for every $k$-algebra $R$
$$ H(R) = \{ g \in G(R) : \rho_g(W \otimes R) = W \otimes R \} = \{ g \in G(R) : \rho_g(W \otimes R) \subseteq W \otimes R \} . $$
:::

*Plan of the proof.* A point of $H$ preserves $W$, since $I_H$ is a Hopf ideal. Conversely, the counit writes the elements of $W$ by matrix coefficients that such a point kills.

::: proof
*Part 1.* By the Hilbert basis theorem $A$ is Noetherian, so $I_H$ has generators $h_1, \dots, h_s$. By @thm:rphf-finiteness each $h_i$ lies in a subcomodule $V_i$ of $(A, \Delta)$ of finite dimension. Take $V = V_1 + \dots + V_s$.

*Part 2.* First, for subspaces $U, U'$ of $A$,
$$ (U \otimes R) \cap (U' \otimes R) = (U \cap U') \otimes R \quad \text{in } A \otimes R . $$ {#eq:agsc-intersection}
To see this, extend a basis $w_1, \dots, w_a$ of $U \cap U'$ to a basis $w_1, \dots, w_b$ of $U$. The classes of $w_{a+1}, \dots, w_b$ in $A/U'$ are linearly independent, since a combination of them in $U'$ lies in $U \cap U'$. So there are linear forms $\lambda_j$ on $A/U'$ with $\lambda_j(w_i) = \delta_{ij}$ for $a < i, j \leq b$. As $0 \to U' \to A \to A/U' \to 0$ splits, $U' \otimes R$ is the kernel of $A \otimes R \to (A/U') \otimes R$. If $z = \sum_{i \leq b} w_i \otimes r_i$ lies in $U' \otimes R$, then $\lambda_j \otimes \mathrm{id}$ sends its image $0$ to $r_j$, so $r_j = 0$ for $j > a$ and $z \in (U \cap U') \otimes R$.

Let $g \in H(R)$ and $w \in W$. Since $I_H$ is a Hopf ideal (@lem:agsc-closed-subgroup), $\Delta(w) \in I_H \otimes A + A \otimes I_H$, and $g$ kills $I_H$, so $\rho_g(w \otimes 1) = (\mathrm{id} \otimes g)\Delta(w) \in I_H \otimes R$. Also $\Delta(w) \in V \otimes A$, so $\rho_g(w \otimes 1) \in V \otimes R$, and by @eq:agsc-intersection it lies in $W \otimes R$. So $\rho_g(W \otimes R) \subseteq W \otimes R$, and the same for $g^{-1}$ gives $W \otimes R = \rho_g\rho_{g^{-1}}(W \otimes R) \subseteq \rho_g(W \otimes R)$.

Conversely let $\rho_g(W \otimes R) \subseteq W \otimes R$. Take a basis $e_1, \dots, e_b$ of $V$ whose first $a$ elements are a basis of $W$, and write $\Delta(e_j) = \sum_i e_i \otimes a_{ij}$. Then $\rho_g(e_j \otimes 1) = \sum_i e_i \otimes g(a_{ij})$ in the free $R$-module $V \otimes R$, so $g(a_{ij}) = 0$ for $j \leq a < i$. Since $e \in H(k)$, $\varepsilon(e_i) = 0$ for $i \leq a$. The counit law $(\varepsilon \otimes \mathrm{id})\Delta = \mathrm{id}$ gives, for $j \leq a$,
$$ e_j = \sum_{i > a} \varepsilon(e_i)a_{ij} , \quad \text{so} \quad g(e_j) = \sum_{i > a} \varepsilon(e_i)g(a_{ij}) = 0 . $$
So $g$ kills $W$, which contains the generators of $I_H$, and $g \in H(R)$. Hence both sets equal $H(R)$.
:::

The proposition holds for all $R$, and this matters: for $H = \alpha_p$ in $\mathbb{G}_a$ the points over fields cannot tell $H$ from the trivial group. In Chapter 5, $W$ becomes a line in an exterior power of $V$, and this builds quotients.

::: check chk:agsc-representations
1. Find $\psi$ of @prop:agsc-regular for the representation of $\mathbb{G}_m$ on $k$ by $\rho(1) = 1 \otimes x^2$.
2. For $H = \alpha_p$ in $\mathbb{G}_a$, show that $V = k1 + kx + \dots + kx^p$ satisfies part 1 of @prop:agsc-stabilizer, and find $W$.
3. For the upper triangular subgroup $V((c))$ of $\mathrm{SL}_2$, why can we not take $V = kc$?
:::
