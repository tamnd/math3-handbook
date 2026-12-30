---
title: The structure of left primitive rings
---

A left primitive ring is a matrix ring over a division ring, or it has every matrix ring over that division ring as a quotient of a subring. Left primitive does not imply right primitive.

In this section $R$ is a left primitive ring, $V$ is a faithful simple left $R$-module, and $D$ is its division ring. The homomorphism $\rho : R \to \operatorname{End}(V_D)$ of @sec:prmt-primitive is injective, since $V$ is faithful. For a subspace $W$ of $V$ let
$$ R_W = \{ r \in R : rW \subseteq W \} . $$

::: theorem thm:prmt-structure (Structure of left primitive rings) {lean="none: Mathlib has no primitive rings"}
Let $R$, $V$ and $D$ be as above.

1. If $\dim V_D = n$ is finite, then $\rho$ is an isomorphism $R \cong \operatorname{End}(V_D) \cong M_n(D)$.
2. Let $W$ be a subspace of $V$ with $\dim W_D = m$ finite. Then $R_W$ is a subring of $R$, the left ideal $\operatorname{Ann}(W)$ is an ideal of $R_W$, and restriction to $W$ gives an isomorphism $R_W / \operatorname{Ann}(W) \cong \operatorname{End}(W_D) \cong M_m(D)$.
3. If $\dim V_D$ is infinite, then for every $m \geq 1$ the ring $M_m(D)$ is a quotient of a subring of $R$.
:::

::: proof
1. The map $\rho$ is injective. Let $T \in \operatorname{End}(V_D)$, and let $v_1, \dots, v_n$ be a basis of $V_D$. By @thm:prmt-density there is $r \in R$ with $r v_i = T v_i$ for all $i$. The maps $\rho(r)$ and $T$ are $D$-linear and agree on a basis, so $\rho(r) = T$. So $\rho$ is onto, and @eq:prmt-end-matrices gives the second isomorphism.

2. The set $R_W$ contains $0$ and $1$, and it is closed under sums and differences. If $rW \subseteq W$ and $sW \subseteq W$, then $rsW \subseteq rW \subseteq W$. So $R_W$ is a subring. For $r \in R_W$ the restriction $r|_W$ is a $D$-linear map of $W$, so $\pi(r) = r|_W$ defines a ring homomorphism $\pi : R_W \to \operatorname{End}(W_D)$. Its kernel is the set of $r$ with $rW = 0$. This is $\operatorname{Ann}(W)$, which lies in $R_W$, since $rW = 0 \subseteq W$. As a kernel it is an ideal of $R_W$. Directly: if $s \in R_W$ and $a \in \operatorname{Ann}(W)$, then $(sa)W = s(aW) = 0$ and $(as)W \subseteq aW = 0$.

The map $\pi$ is onto. Let $T \in \operatorname{End}(W_D)$ and let $w_1, \dots, w_m$ be a basis of $W$. By @thm:prmt-density there is $r \in R$ with $r w_i = T w_i$ for all $i$. Then $rW \subseteq W$, so $r \in R_W$, and $\pi(r) = T$. So $R_W / \operatorname{Ann}(W) \cong \operatorname{End}(W_D)$, and $\operatorname{End}(W_D) \cong M_m(D)$ by @eq:prmt-end-matrices for $W$.

3. If $\dim V_D$ is infinite, then for every $m$ the space $V$ has a subspace $W$ of dimension $m$. Choose $v_1, \dots, v_m$ one after another, each outside the span of the earlier ones. That span is not $V$, since it has finite dimension. Take $W$ to be the span of $v_1, \dots, v_m$. Part 2 ends the proof.
:::

The proofs of @thm:fld-basis-exists and @thm:fld-dimension-invariant in A2 add, subtract and divide by nonzero scalars, and they never use that scalars commute. So they hold word for word for right vector spaces over a division ring, and we use them in this form.

The ideal $\operatorname{Ann}(W)$ of $R_W$ is in general only a left ideal of $R$. In $R = M_2(\mathbb{Q})$ with $W = \mathbb{Q} e_1$, the ring $R_W$ is the ring of upper triangular matrices, $\pi$ sends $\left(\begin{smallmatrix} a & b \\ 0 & d \end{smallmatrix}\right)$ to $a$, and $\operatorname{Ann}(W)$ is the set of matrices with first column $0$. The product $E_{12} E_{21} = E_{11}$ shows that $\operatorname{Ann}(W) R \not\subseteq \operatorname{Ann}(W)$.

::: example ex:prmt-column-finite (Matrices of growing size)
Let $k$ be a field and $V$ a $k$-space with basis $e_1, e_2, \dots$. Let $R = \operatorname{End}_k(V)$. We show in @sec:prmt-examples that $V$ is a faithful simple $R$-module with $D = k$. An element $T$ of $R$ is an infinite matrix with finitely many nonzero entries in each column, since $T e_j$ is a finite combination of the $e_i$. Let $W_m$ be the span of $e_1, \dots, e_m$. Then $R_{W_m}$ is the set of $T$ whose first $m$ columns have zeros below row $m$, and $\pi$ sends $T$ to its upper left $m \times m$ corner. @fig:prmt-structure shows these corners for $m = 1, 2, 3, 4$.
:::

::: figure fig:prmt-structure {fig=a18-prmt-structure width=0.8}
The matrix of an element $T$ of $\operatorname{End}_k(V)$ that lies in $R_{W_m}$ for $m = 1, 2, 3, 4$. The cells marked $0$ are zero, since the first $m$ columns vanish below row $m$. The upper left corner of size $m$ is the image of $T$ in $M_m(k)$, and the four corners are nested.
:::

When $\dim V_D$ is infinite, @lem:prmt-annihilator gives a strictly descending chain of left ideals. Choose $v_1, v_2, \dots$ one after another so that they are independent over $D$; this uses the axiom of dependent choice. Let $W_m$ be the span of $v_1, \dots, v_m$. Since $v_{m+1} \notin W_m$, there is $r \in \operatorname{Ann}(W_m)$ with $r v_{m+1} \neq 0$, so $r \notin \operatorname{Ann}(W_{m+1})$. So
$$ \operatorname{Ann}(W_1) \supsetneq \operatorname{Ann}(W_2) \supsetneq \operatorname{Ann}(W_3) \supsetneq \cdots . $$ {#eq:prmt-chain}

::: proposition prop:prmt-artinian (Left Artinian left primitive rings) {lean="none: Mathlib has IsArtinianRing and IsSimpleRing but no primitive rings"}
For a ring $R$ the following are equivalent.

1. $R$ is left Artinian and left primitive.
2. $R$ is simple and left Artinian.
3. $R \cong M_n(D)$ for a division ring $D$ and some $n \geq 1$.
:::

::: proof
1 gives 3. Let $V$ be a faithful simple module with division ring $D$. If $\dim V_D$ were infinite, @eq:prmt-chain would be an infinite strictly descending chain of left ideals. So $\dim V_D = n$ is finite, and $R \cong M_n(D)$ by @thm:prmt-structure.

3 gives 2. The ring $M_n(D)$ is simple by A6, @thm:artw-matrix-simple. Each left ideal of $M_n(D)$ is closed under left products with the scalar matrices $dI$, so it is a left $D$-subspace of $M_n(D) \cong D^{n^2}$. A strictly descending chain of subspaces has at most $n^2 + 1$ members, so $M_n(D)$ is left Artinian.

2 gives 1, by @prop:prmt-basic, part 1.
:::

In particular, a left Artinian ring $R$ is left primitive exactly when it is right primitive. If $R$ is left primitive, then $R \cong M_n(D)$, and the rows of length $n$ over $D$ form a faithful simple right module. Conversely, let $R$ be right primitive. By the right form of @prop:prmt-basic, part 2, $R$ is prime. So $R$ is semiprime, and it is semisimple by @prop:prsr-artinian. By A6, @thm:artw-artin-wedderburn, $R$ is a product of matrix rings over division rings. A product of two nonzero rings is not prime, so there is one factor, and condition 3 holds. Without a chain condition the two sides differ.

::: theorem thm:prmt-bergman (Bergman's example) {lean="none: stated without proof; Mathlib has no primitive rings"}
There is a ring that has a faithful simple right module and no faithful simple left module [@bergman1964]. Its opposite ring is left primitive and not right primitive.
:::

We do not prove this theorem. We state it to show that the side in @def:prmt-primitive matters. A list of corrections to the paper appeared on page 1000 of the same volume of the journal [@bergman1964]. The second sentence of the theorem follows from the first, since the left modules of $R^{\mathrm{op}}$ are the right modules of $R$.

::: check chk:prmt-structure

1. Let $R$ be a finite left primitive ring. Show that $R \cong M_n(\mathbb{F}_q)$ for a finite field $\mathbb{F}_q$.
2. In $M_3(\mathbb{Q})$ with $W$ the span of $e_1$ and $e_2$, describe $R_W$ and $\operatorname{Ann}(W)$.
3. Give a left primitive ring that is not left Artinian.
:::
