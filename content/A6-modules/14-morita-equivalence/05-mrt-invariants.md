---
title: Morita invariants of rings
---

A property of rings is Morita invariant when $R \sim S$ and $R$ has the property give that $S$ has it.

## The center

::: lemma lem:mrt-center-functor (The center from the module category) {lean="none: the proof needs the natural transformations of the identity functor of a module category, a long argument that is not in Lean yet"}
Let $\mathcal{Z}(R)$ be the set of natural transformations $\alpha$ from the identity functor of $R\text{-Mod}$ to itself, a ring under addition and composition. Then $a \mapsto (m \mapsto am)$ is a ring isomorphism $Z(R) \to \mathcal{Z}(R)$, with inverse $\alpha \mapsto \alpha_R(1)$.
:::

::: proof
For central $a$, the map $m \mapsto am$ is $R$-linear and commutes with each $R$-linear map, so it is natural. Conversely, let $\alpha$ be natural and $a = \alpha_R(1)$. For $m \in M$, the map $\rho_m \colon R \to M$, $x \mapsto xm$, is $R$-linear, and naturality gives $\alpha_M(m) = \alpha_M(\rho_m(1)) = \rho_m(\alpha_R(1)) = am$. For $b \in R$, the map $x \mapsto xb$ on $R$ is $R$-linear, so $\alpha_R(b) = \alpha_R(1)b = ab$. Also $\alpha_R(b) = b\alpha_R(1) = ba$, since $\alpha_R$ is $R$-linear. So $a$ is central. The two maps are inverse, and products go to composites.
:::

::: theorem thm:mrt-center (The center is Morita invariant) {lean="none: the proof rests on the center as the natural transformations of the identity functor, which is not in Lean yet"}
If $R$ and $S$ are Morita equivalent, then $Z(R) \cong Z(S)$.
:::

::: proof
Let $F$, $G$, $\eta$, $\varepsilon$ be an equivalence. For $\alpha \in \mathcal{Z}(R)$ put $\beta_N = \varepsilon_N F(\alpha_{GN})\varepsilon_N^{-1}$. This is natural in $N$, as $\varepsilon$ and $\alpha$ are natural, and $\alpha \mapsto \beta$ is a ring homomorphism $\mathcal{Z}(R) \to \mathcal{Z}(S)$. In the same way, $\beta \mapsto \alpha'$ with $\alpha'_M = \eta_M^{-1}G(\beta_{FM})\eta_M$ is a ring homomorphism back. We show that $\alpha' = \alpha$; the other composite is the identity by the same argument.

Naturality of $\alpha$ for $\eta_M \colon M \to GFM$ gives $\alpha_{GFM} = \eta_M\alpha_M\eta_M^{-1}$. So $\beta_{FM} = \theta^{-1}F(\alpha_M)\theta$ with $\theta = (\varepsilon_{FM}F(\eta_M))^{-1}$, an automorphism of $FM$. As $F$ is fully faithful, $\theta = F(c)$ for an automorphism $c$ of $M$. Naturality of $\alpha$ for $c$ gives $c\alpha_M = \alpha_Mc$, so $\theta$ commutes with $F(\alpha_M)$, and $\beta_{FM} = F(\alpha_M)$. Then $\alpha'_M = \eta_M^{-1}GF(\alpha_M)\eta_M = \alpha_M$ by the naturality of $\eta$. With @lem:mrt-center-functor, $Z(R) \cong \mathcal{Z}(R) \cong \mathcal{Z}(S) \cong Z(S)$.
:::

::: theorem thm:mrt-commutative (Commutative rings) {lean="none: the proof rests on the Morita invariance of the center, which is not in Lean yet"}
Commutative rings are Morita equivalent exactly when they are isomorphic.
:::

::: proof
For commutative rings $Z(R) = R$ and $Z(S) = S$, so @thm:mrt-center gives $R \cong S$. Isomorphic rings are Morita equivalent.
:::

So $\mathbb{Z}$ is Morita equivalent to each $M_n(\mathbb{Z})$, but to no commutative ring other than $\mathbb{Z}$.

## Ideals

A two-sided ideal $I$ of $R$ gives the class $\mathcal{C}_I$ of the left modules $M$ with $IM = 0$, the modules over $R/I$.

::: proposition prop:mrt-ideals (Ideals are Morita invariant) {lean="none: the classes of modules killed by an ideal and their closure properties need a long argument with annihilators, which is not in Lean yet"}
1. A class $\mathcal{C}$ of left $R$-modules is a class $\mathcal{C}_I$ exactly when it is closed under submodules, quotients and products. Then $I$ is unique, and $I \subseteq J$ exactly when $\mathcal{C}_J \subseteq \mathcal{C}_I$.
2. If $R \sim S$, there is a bijection from the two-sided ideals of $R$ to those of $S$ that keeps inclusions. In particular, $R$ is a simple ring exactly when $S$ is.
:::

::: proof
1. $\mathcal{C}_I$ is closed as stated. Conversely, let $\mathcal{C}$ be closed, and let $I$ be the set of $a$ with $aM = 0$ for all $M \in \mathcal{C}$, a two-sided ideal. For each $a \notin I$ choose $X_a \in \mathcal{C}$ and $y_a \in X_a$ with $ay_a \neq 0$. The map $R \to \prod_{a \notin I} X_a$, $x \mapsto (xy_a)_a$, has kernel $I$: it contains $I$, and it misses each $a \notin I$. So $R/I$ is a submodule of a product and lies in $\mathcal{C}$. Each module over $R/I$ is a quotient of a direct sum of copies of $R/I$, which is a submodule of a product, so $\mathcal{C}_I \subseteq \mathcal{C}$. Also $\mathcal{C} \subseteq \mathcal{C}_I$ by the choice of $I$. The ideal $I$ is the set of $a$ with $a(R/I) = 0$, so it is unique, and the last claim follows.

2. An equivalence keeps injective and surjective maps by @thm:mrt-keeps. It keeps products, since a product is a module with maps $\pi_i$ such that the maps into it are the families of maps into the factors, and $F$ is fully faithful. Each $S$-module is isomorphic to some $FM$. So $F$ and $G$, with images taken up to isomorphism, give inverse bijections between the closed classes of $R\text{-Mod}$ and of $S\text{-Mod}$. Then 1 completes the proof.
:::

## Semisimple rings

::: proposition prop:mrt-semisimple (The Morita class of a semisimple ring) {lean="none: the proof rests on the Morita theorem, which is not in Lean yet"}
Let $R = M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r)$ with division rings $D_i$. The rings Morita equivalent to $R$ are, up to isomorphism, the rings $M_{m_1}(D_1) \times \dots \times M_{m_r}(D_r)$ with all $m_i \geq 1$.
:::

::: proof
By @thm:mrt-morita and its converse, the rings $S$ with $R \sim S$ are the rings $\operatorname{End}_R(P)^{\mathrm{op}}$ with $P$ a progenerator. Let $V_i = D_i^{n_i}$ be the simple module of the factor $M_{n_i}(D_i)$, with $\operatorname{End}_R(V_i) \cong D_i^{\mathrm{op}}$ by @thm:artw-matrix-simple. Each module is semisimple by @thm:ssm-ring-modules. A simple module $U$ is $e_iU$ for one of the central idempotents $e_i$ of the factors, so $U \cong V_i$ by @thm:artw-matrix-simple. So each finitely generated module is $P = V_1^{m_1} \oplus \dots \oplus V_r^{m_r}$, and it is projective since $R$ is semisimple. Since $R \cong V_1^{n_1} \oplus \dots \oplus V_r^{n_r}$, @thm:flen-krull-schmidt shows that $R$ is a summand of some $P^n$ exactly when all $m_i \geq 1$. So these are the progenerators. By @thm:ssm-end-isotypic, $\operatorname{End}_R(P) \cong \prod_i M_{m_i}(D_i^{\mathrm{op}})$, and the transpose gives $\operatorname{End}_R(P)^{\mathrm{op}} \cong \prod_i M_{m_i}(D_i)$.
:::

::: check chk:mrt-invariants
1. Are $\mathbb{Q} \times \mathbb{Q}$ and $M_2(\mathbb{Q})$ Morita equivalent?
2. What is the center of $M_3(\mathbb{Q} \times \mathbb{Q})$?
3. How many two-sided ideals has $M_5(\mathbb{Z}/6)$?
:::
