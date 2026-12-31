---
title: Representations and stabilizers
---

A representation of a group scheme is a comodule over its Hopf algebra. In this section we show that each representation of finite dimension sits inside copies of the regular representation. Then we show that each closed subgroup scheme is the stabilizer of a subspace in a representation of finite dimension. Chapter 5 starts from this fact to build quotients.

## Comodules and the regular representation

We recall two results from F14. By @thm:tnag-comodules a representation of $G$ on a vector space $V$ is the same as a right comodule structure $\rho \colon V \to V \otimes A$ on $V$, where $A = \mathcal{O}(G)$. A point $g \in G(R)$ acts by $g(v \otimes 1) = (\mathrm{id} \otimes g)\rho(v)$, as in @eq:tnag-action. By @thm:rphf-finiteness each element of a comodule lies in a subcomodule of finite dimension. So each representation is the union of its subrepresentations of finite dimension.

The algebra $A$ with $\rho = \Delta$ is the *regular representation*, and there $g$ acts by the right translation $\rho_g$. We have $\rho_g\rho_h = \rho_{gh}$, since $(\rho_g\rho_h f)(x) = (\rho_h f)(xg) = f(xgh)$. A subspace $V \subseteq A$ with $\Delta(V) \subseteq V \otimes A$ is a subrepresentation. Then $\rho_g(V \otimes R) \subseteq V \otimes R$ for all $R$ and all $g \in G(R)$.

::: proposition prop:agsc-regular (Embedding in the regular representation) {lean="none: Mathlib has comodules only in special cases, and no embedding of a comodule into a free comodule"}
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

::: example ex:agsc-ga-regular (The plane representation of $\mathbb{G}_a$)
In @eq:tnag-unipotent the group $\mathbb{G}_a$ acts on $k^2$ by $\rho(e_1) = e_1 \otimes 1$ and $\rho(e_2) = e_2 \otimes 1 + e_1 \otimes x$. Here $c_{11} = c_{22} = 1$, $c_{12} = x$ and $c_{21} = 0$. So $\psi(e_1) = (1, 0)$ and $\psi(e_2) = (x, 1)$ in $k[x]^2$. Indeed $\Delta$ sends $(x, 1)$ to $(x \otimes 1 + 1 \otimes x, 1 \otimes 1) = (x, 1) \otimes 1 + (1, 0) \otimes x$, which is the image of $\rho(e_2)$.
:::

By @thm:tnag-algebraic, an algebraic group scheme $G$ has a faithful representation $V$ of finite dimension. Then $G \to \mathrm{GL}_V$ is a closed embedding, so $G$ is a closed subgroup scheme of $\mathrm{GL}_m$ with $m = \dim V$. The proof there takes $V$ inside the regular representation.

## Stabilizers

Let $V$ be a representation of finite dimension and $W \subseteq V$ a subspace. For each $R$ the points $g \in G(R)$ with $g(W \otimes R) = W \otimes R$ form a subgroup of $G(R)$, the *stabilizer* of $W$. We first compute one stabilizer in $\mathrm{SL}_2$.

::: example ex:agsc-stabilizer-borel (The upper triangular subgroup of $\mathrm{SL}_2$)
Let $A = \mathcal{O}(\mathrm{SL}_2) = k[a, b, c, d]/(ad - bc - 1)$, as in @ex:agsc-sl2-hopf. The upper triangular matrices form the closed subgroup scheme $B = V((c))$. By @ex:agsc-sl2-hopf we have $\Delta(c) = c \otimes a + d \otimes c$ and $\Delta(d) = c \otimes b + d \otimes d$. So $V = kc + kd$ is a subrepresentation of $A$ that contains the generator $c$ of the ideal. An element $sc + td$ vanishes at the identity matrix only if $t = 0$, so $W = V \cap (c) = kc$. For $g \in \mathrm{SL}_2(R)$ with entries $a(g), \dots, d(g)$ we get
$$ \rho_g(c \otimes 1) = (\mathrm{id} \otimes g)\Delta(c) = c \otimes a(g) + d \otimes c(g) . $$
This lies in $W \otimes R = c \otimes R$ exactly when $c(g) = 0$, that is, when $g \in B(R)$. Then $a(g)$ is a unit, since $a(g)d(g) = 1$, so $\rho_g(W \otimes R) = W \otimes R$.
:::

The next proposition says that this happens for every closed subgroup scheme. We follow the proof of [@milne2015a, Theorem 4.19].

::: proposition prop:agsc-stabilizer (Closed subgroups are stabilizers) {lean="none: Mathlib has no closed subgroup schemes and no right translation on the Hopf algebra of a group scheme"}
Let $G$ be an algebraic group scheme with $A = \mathcal{O}(G)$, and $H$ a closed subgroup scheme with the ideal $I_H$.

1. There is a subspace $V \subseteq A$ of finite dimension with $\Delta(V) \subseteq V \otimes A$ that contains a set of generators of the ideal $I_H$.
2. Let $V$ be as in part 1 and $W = V \cap I_H$. Then for every $k$-algebra $R$
$$ H(R) = \{ g \in G(R) : \rho_g(W \otimes R) = W \otimes R \} = \{ g \in G(R) : \rho_g(W \otimes R) \subseteq W \otimes R \} . $$
:::

*Plan of the proof.* Part 1 comes from the Hilbert basis theorem and the finiteness of comodules. For part 2, a point of $H$ preserves $W$, because $I_H$ is a Hopf ideal. Conversely, the counit expresses the elements of $W$ by the matrix coefficients that a point preserving $W$ must kill.

::: proof
*Part 1.* The algebra $A$ is finitely generated, so it is Noetherian by the [[hilbert-basis-theorem|Hilbert basis theorem]], and $I_H$ has generators $h_1, \dots, h_s$. By @thm:rphf-finiteness, applied to the comodule $(A, \Delta)$, each $h_i$ lies in a subcomodule $V_i$ of finite dimension. The sum $V = V_1 + \dots + V_s$ has finite dimension, and $\Delta(V) \subseteq V \otimes A$.

*Part 2.* First we need a fact on tensor products. Let $U, U'$ be subspaces of $A$. Then
$$ (U \otimes R) \cap (U' \otimes R) = (U \cap U') \otimes R \quad \text{in } A \otimes R . $$ {#eq:agsc-intersection}
To see this, extend a basis $w_1, \dots, w_a$ of $U \cap U'$ to a basis $w_1, \dots, w_b$ of $U$. The classes of $w_{a+1}, \dots, w_b$ in $A/U'$ are linearly independent, because a combination of them in $U'$ lies in $U \cap U'$. So there are linear forms $\lambda_j$ on $A/U'$ with $\lambda_j(w_i) = \delta_{ij}$ for $a < i, j \leq b$. The sequence $0 \to U' \to A \to A/U' \to 0$ splits, so $U' \otimes R$ is the kernel of $A \otimes R \to (A/U') \otimes R$. Let $z = \sum_{i \leq b} w_i \otimes r_i$ in $U \otimes R$ lie in $U' \otimes R$. Then its image in $(A/U') \otimes R$ is $0$, and $\lambda_j \otimes \mathrm{id}$ sends this image to $r_j$. So $r_j = 0$ for $j > a$, and $z \in (U \cap U') \otimes R$. The other inclusion is clear.

Let $g \in H(R)$ and $w \in W$. Since $I_H$ is a Hopf ideal (@lem:agsc-closed-subgroup), we have $\Delta(w) \in I_H \otimes A + A \otimes I_H$. The point $g$ kills $I_H$, so
$$ \rho_g(w \otimes 1) = (\mathrm{id} \otimes g)\Delta(w) \in I_H \otimes R . $$
Also $\Delta(w) \in V \otimes A$, so $\rho_g(w \otimes 1) \in V \otimes R$. By @eq:agsc-intersection we get $\rho_g(w \otimes 1) \in W \otimes R$. Hence $\rho_g(W \otimes R) \subseteq W \otimes R$. The same holds for $g^{-1} \in H(R)$, and so $W \otimes R = \rho_g\rho_{g^{-1}}(W \otimes R) \subseteq \rho_g(W \otimes R)$. So $\rho_g(W \otimes R) = W \otimes R$.

Conversely let $g \in G(R)$ with $\rho_g(W \otimes R) \subseteq W \otimes R$. Take a basis $e_1, \dots, e_b$ of $V$ such that $e_1, \dots, e_a$ is a basis of $W$, and write $\Delta(e_j) = \sum_i e_i \otimes a_{ij}$ with $a_{ij} \in A$. Then $\rho_g(e_j \otimes 1) = \sum_i e_i \otimes g(a_{ij})$. The $e_i \otimes 1$ form a basis of the free $R$-module $V \otimes R$. So for $j \leq a$ the condition gives $g(a_{ij}) = 0$ for all $i > a$. The neutral element $e$ lies in $H(k)$, so $\varepsilon$ vanishes on $I_H$ and $\varepsilon(e_i) = 0$ for $i \leq a$. The counit law $(\varepsilon \otimes \mathrm{id})\Delta = \mathrm{id}$ gives, for $j \leq a$,
$$ e_j = \sum_{i = 1}^{b} \varepsilon(e_i)a_{ij} = \sum_{i > a} \varepsilon(e_i)a_{ij} , \quad \text{so} \quad g(e_j) = \sum_{i > a} \varepsilon(e_i)g(a_{ij}) = 0 . $$
So $g$ kills $W$. The space $W$ contains the generators $h_i$ of $I_H$, so $g$ kills $I_H$ and $g \in H(R)$. Both sets in part 2 are therefore equal to $H(R)$.
:::

The proof gives more: $I_H$ is generated by the coefficients $a_{ij}$ with $j \leq a < i$. They lie in $I_H$ by the first half, applied to the quotient map $A \to A/I_H$, a point of $H$. The proposition holds for all $R$, and this matters. For $H = \alpha_p$ in $G = \mathbb{G}_a$ the points over fields cannot tell $H$ from the trivial group. The condition for all $R$ can. In Chapter 5 a subspace $W$ of dimension $a$ becomes a line in an exterior power of $V$, and $H$ becomes the stabilizer of a line.

::: check chk:agsc-representations
1. Find $\psi$ of @prop:agsc-regular for the representation of $\mathbb{G}_m$ on $k$ by $\rho(1) = 1 \otimes x^2$.
2. For $H = \alpha_p$ in $\mathbb{G}_a$, show that $V = k1 + kx + \dots + kx^p$ satisfies part 1 of @prop:agsc-stabilizer, and find $W$.
3. In @ex:agsc-stabilizer-borel, why can we not take $V = kc$?
:::
