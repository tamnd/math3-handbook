---
title: Factor congruences
---

A product $B \times C$ carries two congruences, the kernels of its projections. They meet in $\Delta$, and together they reach each pair in two steps. This property finds the products inside an algebra.

::: proposition prop:alc-factor (Products and pairs of congruences) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $A$, $B$ and $C$ be algebras of one language. Then $A \cong B \times C$ exactly when there are $\theta, \varphi \in \operatorname{Con} A$ with
$$ \theta \cap \varphi = \Delta_A, \qquad \theta \circ \varphi = \nabla_A, \qquad A/\theta \cong B, \qquad A/\varphi \cong C . $$ {#eq:alc-factor}
:::

::: proof
First let $h \colon A \to B \times C$ be an isomorphism. Put $\theta = \ker(\pi_1 \circ h)$ and $\varphi = \ker(\pi_2 \circ h)$. If $(a, a') \in \theta \cap \varphi$, then $h(a)$ and $h(a')$ agree in both coordinates, so $a = a'$. Let $a, a' \in A$. Since $h$ is onto, some $a''$ has $h(a'') = (\pi_1 h(a), \pi_2 h(a'))$. Then $a \mathrel{\theta} a'' \mathrel{\varphi} a'$. The maps $\pi_1 \circ h$ and $\pi_2 \circ h$ are onto, so @thm:alc-isomorphism (1) gives $A/\theta \cong B$ and $A/\varphi \cong C$.

Conversely, let @eq:alc-factor hold. By @prop:alc-product-universal, $h(a) = (a/\theta, a/\varphi)$ is a homomorphism $A \to A/\theta \times A/\varphi$ with kernel $\theta \cap \varphi = \Delta_A$. So $h$ is injective. Given $a$ and $a'$, pick $a''$ with $a \mathrel{\theta} a'' \mathrel{\varphi} a'$. Then $h(a'') = (a/\theta, a'/\varphi)$, so $h$ is onto. Finally, isomorphisms $A/\theta \cong B$ and $A/\varphi \cong C$ give $A/\theta \times A/\varphi \cong B \times C$, coordinate by coordinate.
:::

The inverse of the relation $\theta \circ \varphi$ is $\varphi \circ \theta$, since $\theta$ and $\varphi$ are symmetric. So $\theta \circ \varphi = \nabla_A$ gives $\varphi \circ \theta = \nabla_A$, and the condition does not depend on the order. Two relations $\theta$ and $\varphi$ *permute* when $\theta \circ \varphi = \varphi \circ \theta$.

::: definition def:alc-factor-congruence (Factor congruence) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
A pair $\theta, \varphi \in \operatorname{Con} A$ with $\theta \cap \varphi = \Delta_A$ and $\theta \circ \varphi = \nabla_A$ is a *pair of factor congruences*. A **factor congruence** is a member of such a pair. An algebra $A$ with more than one element is **directly indecomposable** when $A \cong B \times C$ gives that $B$ or $C$ has one element.
:::

Burris and Sankappanavar ask instead for $\theta \cap \varphi = \Delta_A$, $\theta \vee \varphi = \nabla_A$, and that $\theta$ and $\varphi$ permute [@burrissankappanavar1981, Chapter II, Definition 7.4, p. 52]. The two forms agree. Our pair permutes, and $\theta \circ \varphi \subseteq \theta \vee \varphi$. Conversely, if $\theta$ and $\varphi$ permute, then $\theta \circ \varphi \circ \theta \circ \varphi = \theta \circ \varphi$. So $\theta \circ \varphi$ is an equivalence relation that contains $\theta$ and $\varphi$, and it contains $\theta \vee \varphi = \nabla_A$.

The pair $\Delta_A, \nabla_A$ is a pair of factor congruences. In a pair, $\theta = \Delta_A$ gives $\varphi = \theta \circ \varphi = \nabla_A$, and $\varphi = \nabla_A$ gives $\theta = \theta \cap \varphi = \Delta_A$. Also $A/\theta$ has one element exactly when $\theta = \nabla_A$.

Let $|A| > 1$. Then $A$ is directly indecomposable exactly when its only factor congruences are $\Delta_A$ and $\nabla_A$. First let $A$ be directly indecomposable, and let $\theta, \varphi$ be a pair of factor congruences. Then $A \cong A/\theta \times A/\varphi$ by @prop:alc-factor. So $A/\theta$ or $A/\varphi$ has one element. Thus $\theta = \nabla_A$, or $\varphi = \nabla_A$ and $\theta = \Delta_A$. Conversely, let $A \cong B \times C$. The proof of @prop:alc-factor gives a pair $\theta, \varphi$ with $A/\theta \cong B$ and $A/\varphi \cong C$. By hypothesis $\theta$ is $\Delta_A$ or $\nabla_A$. If $\theta = \nabla_A$, then $B$ has one element. If $\theta = \Delta_A$, then $\varphi = \nabla_A$, and $C$ has one element.

::: example ex:alc-z4 (A cyclic group that does not split)
The subgroups of $\mathbb{Z}/4$ are $\{0\} \subset \{0, 2\} \subset \mathbb{Z}/4$, so its congruences form a chain, by @sec:alc-congruences. In a chain, $\theta \cap \varphi$ is the smaller of the two. So $\theta \cap \varphi = \Delta$ forces $\theta = \Delta$ or $\varphi = \Delta$, and $\mathbb{Z}/4$ is directly indecomposable. In contrast, $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$, as @exr:alc-z6 shows with factor congruences.
:::

::: proposition prop:alc-finite-product (Finite algebras split) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Each finite algebra is isomorphic to a product of finitely many directly indecomposable algebras.
:::

::: proof
Induction on $|A|$. If $|A| = 1$, then $A$ is isomorphic to the empty product, which has one element. If $A$ is directly indecomposable, it is a product with one factor. Otherwise $A \cong B \times C$ with $|B|, |C| \ge 2$. Then $|B|, |C| < |A|$, so $B \cong \prod_{i \in I} B_i$ and $C \cong \prod_{j \in J} C_j$ with finite disjoint $I$, $J$ and directly indecomposable factors. The proof uses that products are associative up to isomorphism. Here $B \times C \cong \prod_{k \in I \cup J} D_k$ with $D_k$ the factor $B_k$ or $C_k$, by the map that keeps each coordinate. It is a homomorphism, since the operations act in each coordinate.
:::

Burris and Sankappanavar prove this result by induction on $|A|$ [@burrissankappanavar1981, Chapter II, Theorem 7.10, p. 54]. They count an algebra with one element as directly indecomposable [@burrissankappanavar1981, Chapter II, Definition 7.6, p. 53], so their induction starts there. Their Corollary 7.7 on p. 53 is the criterion above.

For a commutative ring $R$ and ideals $I$, $J$ with $I + J = R$, the congruences $\theta_I$ and $\theta_J$ satisfy $\theta_I \circ \theta_J = \nabla_R$. Write $1 = i + j$ with $i \in I$ and $j \in J$. For $a, b \in R$ put $c = aj + bi$. Then $c - a = (b - a)i \in I$ and $c - b = (a - b)j \in J$, so $a \mathrel{\theta_I} c \mathrel{\theta_J} b$. Also $\theta_I \cap \theta_J = \theta'$ with $\theta' = \theta_{I \cap J}$. By @thm:alc-isomorphism (3), $\theta_I/\theta'$ and $\theta_J/\theta'$ are congruences of $R/(I \cap J)$, with the quotients $R/I$ and $R/J$. They meet in $\Delta$: if $a/\theta'$ and $b/\theta'$ are related by both, then $a \mathrel{\theta'} b$. Apply $\nu_{\theta'}$ to the chain $a \mathrel{\theta_I} c \mathrel{\theta_J} b$. This gives $(\theta_I/\theta') \circ (\theta_J/\theta') = \nabla$, since $\nu_{\theta'}$ is onto. So @prop:alc-factor gives the Chinese remainder theorem $R/(I \cap J) \cong R/I \times R/J$ (@thm:rcrt-crt). @fig:alc-factor shows a pair of factor congruences of a product of two chains.

::: figure fig:alc-factor {fig=a14-alc-factor width=0.6}
The product $\mathbf{2} \times \mathbf{3}$ of the chains $\mathbf{2}$ and $\mathbf{3}$ as a grid. The classes of $\theta$ are the rows, and those of $\varphi$ are the columns. Each row meets each column in one point, so $\theta \cap \varphi = \Delta$ and $\theta \circ \varphi = \nabla$.
:::

::: check chk:alc-factor-congruences

1. Show that the chain $\mathbf{3}$ is directly indecomposable.
2. Let $\theta, \varphi$ be a pair of factor congruences of $A$. Show that $\theta \vee \varphi = \nabla_A$ in $\operatorname{Con} A$.
:::
