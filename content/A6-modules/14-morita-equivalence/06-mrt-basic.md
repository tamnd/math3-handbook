---
title: Basic algebras and the Brauer group
---

Over a left Artinian ring, each Morita class holds a basic ring, in which no indecomposable projective module repeats. This section finds it and uses it to compare Morita and Brauer equivalence.

## Basic rings

Let $R$ be left Artinian. Then $R$ has finite length as a left module by @thm:jrad-hopkins-levitzki. By @thm:flen-krull-schmidt and @thm:lmod-summands-idempotents, $R = Re_1 \oplus \dots \oplus Re_m$ with complete orthogonal [[primitive-idempotent|primitive idempotents]] $e_i$. The $Re_i$ are the [[principal-indecomposable-module|principal indecomposable modules]] (@def:jrad-principal-indecomposable), and @thm:flen-krull-schmidt shows that their isomorphism classes, with multiplicities, do not depend on the choice of the $e_i$.

::: definition def:mrt-basic-algebra (Basic ring)
A left Artinian ring $R$ is a **basic ring** when, in a decomposition $R = Re_1 \oplus \dots \oplus Re_m$ into principal indecomposable modules, no two of the $Re_i$ are isomorphic. A basic algebra over a field is a basic ring that is a finite dimensional algebra.
:::

A division ring is basic, with $m = 1$. So is a product $D_1 \times \dots \times D_m$ of division rings: the unit $e_i$ of $D_i$ acts as $1$ on $Re_i = D_i$ and as $0$ on $Re_j$ for $j \neq i$. The ring $M_2(k)$ is not basic: $M_2(k)E_{11} \cong M_2(k)E_{22}$, as both are the column module $k^2$.

::: theorem thm:mrt-basic (The basic ring of a Morita class)
Let $R = Re_1 \oplus \dots \oplus Re_m$ be left Artinian with complete orthogonal primitive idempotents $e_i$. Choose $i_1, \dots, i_s$ such that each $Re_i$ is isomorphic to exactly one $Re_{i_j}$, and put $e = e_{i_1} + \dots + e_{i_s}$. Then

1. $e$ is a full idempotent, and $R \sim eRe$;
2. $eRe$ is a basic ring, with the decomposition $eRe = eRe_{i_1} \oplus \dots \oplus eRe_{i_s}$.
:::

::: proof
1. $e$ is an idempotent, since the $e_{i_j}$ are orthogonal, and $Re = Re_{i_1} \oplus \dots \oplus Re_{i_s}$. Each $Re_i$ is isomorphic to a summand of $Re$, so $R$ is a summand of $(Re)^m$, and $Re$ is a generator. By @prop:mrt-full-idempotent, $e$ is full, and @cor:mrt-corner gives $R \sim eRe$ with the equivalence $F(M) = eM$.

2. $F(Re) = eRe$ is the ring $eRe$ as a left module over itself. The module $Re$ is Artinian, as a summand of $R$, so $eRe$ is left Artinian by @thm:mrt-keeps. The $e_{i_j}$ lie in $eRe$, they are orthogonal, and their sum $e$ is the unit of $eRe$. So $eRe = \bigoplus_j (eRe)e_{i_j}$, and $(eRe)e_{i_j} = eRe_{i_j} = F(Re_{i_j})$. Each $F(Re_{i_j})$ is indecomposable by @thm:mrt-keeps, so each $e_{i_j}$ is primitive in $eRe$. If $F(Re_{i_j}) \cong F(Re_{i_l})$, then $Re_{i_j} \cong GF(Re_{i_j}) \cong GF(Re_{i_l}) \cong Re_{i_l}$, so $j = l$.
:::

We call $eRe$ the basic ring of $R$. @exr:mrt-basic-unique shows that it does not depend on the choices, up to isomorphism, and that Morita equivalent left Artinian rings have isomorphic basic rings.

::: example ex:mrt-basic-examples (Basic rings)
1. Let $R = M_2(k) \times k$. The idempotents $(E_{11}, 0)$, $(E_{22}, 0)$, $(0, 1)$ are complete and orthogonal. Each $e$ of them has $eRe \cong k$, so $\operatorname{End}_R(Re) \cong k$ has no idempotents other than $0$ and $1$, and $e$ is primitive. The first two give isomorphic modules. With $e = (E_{11}, 1)$, $eRe = kE_{11} \times k \cong k \times k$. So $M_2(k) \times k \sim k \times k$, as in @ex:mrt-product.
2. $\Lambda = T_2(k)$ is basic: its principal indecomposable modules $\Lambda E_{11}$ and $\Lambda E_{22}$ have dimensions $1$ and $2$ (@fig:jrad-pims).
3. The path algebra $kA_2$ of the quiver $1 \xrightarrow{a} 2$ is isomorphic to $\Lambda$ by $e_1 \mapsto E_{22}$, $e_2 \mapsto E_{11}$, $a \mapsto E_{12}$, so it is basic. Each path algebra $kQ$ of a finite quiver without oriented cycles is basic. Its module $kQe_v$ has the paths that start at $v$ as a basis. The space $\operatorname{Hom}(kQe_v, kQe_w) \cong e_vkQe_w$ (@prop:mrt-full-idempotent) is spanned by the paths from $w$ to $v$. So $kQe_v \cong kQe_w$ needs paths both ways, and then $v = w$. Also $e_vkQe_v = ke_v$, so $kQe_v$ is indecomposable.
:::

@fig:mrt-basic shows these rings by quivers: one vertex for each principal indecomposable module up to isomorphism.

::: figure fig:mrt-basic {fig=a6-mrt-basic width=0.95}
Three Morita classes and their basic rings. Left: $M_2(k) \times k$ has three principal indecomposable modules, two of them isomorphic, and its basic ring $k \times k$ has two vertices. Middle: $T_2(k)$ and $kA_2$ are basic, with two vertices and one arrow. Right: $M_3(k)$ is in the class of $k$, one vertex.
:::

For a product of matrix rings, the basic ring can be found and checked by a program.

::: algorithm alg:mrt-basic (The basic ring of a product of matrix rings)
Input: a prime $p$ and sizes $n_1, \dots, n_r$. Output: the idempotent $e$ of @thm:mrt-basic for $R = M_{n_1}(\mathbb{F}_p) \times \dots \times M_{n_r}(\mathbb{F}_p)$, and the dimensions of $R$, $ReR$ and $eRe$.

1. write $R$ as the block diagonal matrices of size $n_1 + \dots + n_r$, with the basis of the matrix units of the blocks
2. let $e$ have a $1$ in the first place of each block and $0$ elsewhere
3. check that $e^2 = e$ and that $e$ lies in the span of the basis
4. compute $\dim ReR$ from the products $aeb$ of basis elements, and check that it is $\dim R$
5. compute $eRe$ from the products $eae$, and check that it is commutative; return $e$ and the three dimensions
:::

The function `BasicAlgebra` of `examples/A6/morita` does steps 3 to 5. Step 4 is @prop:mrt-full-idempotent. Step 5 suits products of matrix rings over $\mathbb{F}_p$, whose basic ring is $\mathbb{F}_p^r$. It rejects basic rings that are not commutative, such as $T_2(\mathbb{F}_p)$ with $e = 1$. @exr:mrt-compute-basic uses it.

## Brauer equivalence is Morita equivalence

Chapter 13 called central simple algebras $A$ and $B$ over a field $k$ Brauer equivalent when $M_m(A) \cong M_n(B)$ (@def:csa-brauer-equivalence).

::: proposition prop:mrt-brauer (Brauer and Morita equivalence)
Central simple algebras $A$ and $B$ over a field $k$ are Brauer equivalent exactly when they are Morita equivalent over $k$.
:::

::: proof
If $M_m(A) \cong M_n(B)$ as $k$-algebras, then $A \sim M_m(A) \cong M_n(B) \sim B$ over $k$ by @thm:mrt-matrix, whose functors are $k$-linear. Conversely, let $F$ be a $k$-linear equivalence. By @thm:artw-wedderburn, $A \cong M_r(D)$ and $B \cong M_s(D')$ as $k$-algebras, with division algebras $D$ and $D'$. The simple $A$-module $V = D^r$ goes to a simple $B$-module $FV$ by @thm:mrt-keeps, and $FV \cong D'^s$, the only one by @thm:artw-matrix-simple. Since $F$ is fully faithful and $k$-linear, it gives a $k$-algebra isomorphism $\operatorname{End}_A(V) \to \operatorname{End}_B(FV)$. These are $D^{\mathrm{op}}$ and $D'^{\mathrm{op}}$ as $k$-algebras by @thm:artw-matrix-simple, so $D \cong D'$ over $k$. Then $M_s(A) \cong M_{rs}(D) \cong M_{rs}(D') \cong M_r(B)$ as $k$-algebras, and $A$ and $B$ are Brauer equivalent by @def:csa-brauer-equivalence.
:::

The condition "over $k$" is needed. Let $k = \mathbb{Q}(\sqrt 2)$, $D = (-1, \sqrt 2)_k$ and $D' = (-1, -\sqrt 2)_k$. The automorphism $\sqrt 2 \mapsto -\sqrt 2$ of $k$, with $i \mapsto i$ and $j \mapsto j$, is a ring isomorphism $D \to D'$, so $D \sim D'$ as rings. Embed $k$ in $\mathbb{R}$ with $\sqrt 2 > 0$. Then $D \otimes_k \mathbb{R}$ has the zero divisor $j - 2^{1/4}$, since $j^2 = \sqrt 2$, and $D' \otimes_k \mathbb{R} \cong (-1, -1)_{\mathbb{R}} = \mathbb{H}$ after $j \mapsto 2^{-1/4}j$. A $k$-algebra isomorphism $D \cong D'$ would give $D \otimes_k \mathbb{R} \cong \mathbb{H}$, which has no zero divisors. So $D$ and $D'$ are not Brauer equivalent. @fig:mrt-brauer shows the Morita classes of the simple algebras over $\mathbb{R}$.

::: figure fig:mrt-brauer {fig=a6-mrt-brauer width=0.9}
The simple finite dimensional algebras over $\mathbb{R}$ in three Morita classes, the columns $M_n(\mathbb{R})$, $M_n(\mathbb{C})$ and $M_n(\mathbb{H})$ for $n = 1, 2, 3$. The columns of $\mathbb{R}$ and $\mathbb{H}$ are central over $\mathbb{R}$ and are the two classes of $\operatorname{Br}(\mathbb{R})$. The column of $\mathbb{C}$ has center $\mathbb{C}$.
:::

::: check chk:mrt-basic
1. What is the basic ring of $M_4(\mathbb{H})$?
2. Is $k \times k$ a basic ring?
3. Are $M_2(\mathbb{H})$ and $\mathbb{H}$ Brauer equivalent?
:::
