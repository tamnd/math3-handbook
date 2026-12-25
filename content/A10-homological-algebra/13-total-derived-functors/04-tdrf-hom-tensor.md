---
title: RHom and the derived tensor product
---

## The derived Hom

Let $R$ be a ring. Write $\mathsf{K}(R)$ and $\mathsf{D}(R)$ for the categories of complexes of left $R$-modules. For a complex $A$ the functor $\operatorname{Hom}^\bullet_R(A, -)$ keeps shifts and cones without a sign, so it is a triangulated functor $\mathsf{K}(R) \to \mathsf{D}(\mathbb{Z})$.

::: definition def:tdrf-rhom (Derived Hom) {lean="none: Mathlib has no the derived Hom of complexes of modules"}
The **derived Hom** $\mathbf{R}\operatorname{Hom}_R(A, B)$ is the value at $B$ of the total derived functor of $\operatorname{Hom}^\bullet_R(A, -)$ on the right. So it is $\operatorname{Hom}^\bullet_R(A, I)$, where $B \to I$ is a quasi-isomorphism to a K-injective complex.
:::

::: proposition prop:tdrf-rhom (Two ways to compute) {lean="none: the statement uses the derived Hom of complexes of modules, which Mathlib does not have"}
1. $H^n(\mathbf{R}\operatorname{Hom}_R(A, B)) \cong \operatorname{Hom}_{\mathsf{D}(R)}(A, B[n])$. For modules this is $\operatorname{Ext}^n_R(A, B)$.
2. Let $P \to A$ be a quasi-isomorphism with $P$ K-projective. Then $\mathbf{R}\operatorname{Hom}_R(A, B) \cong \operatorname{Hom}^\bullet_R(P, B)$. So $\mathbf{R}\operatorname{Hom}_R$ is a functor of both variables on $\mathsf{D}(R)$.
:::

::: proof
1. By @thm:chcx-hom-cohomology the left side is $\operatorname{Hom}_{\mathsf{K}(R)}(A, I[n])$. This is $\operatorname{Hom}_{\mathsf{D}(R)}(A, I[n])$, since $I$ is K-injective. For modules use @thm:dcat-ext.
2. The maps $\operatorname{Hom}^\bullet_R(P, B) \to \operatorname{Hom}^\bullet_R(P, I) \leftarrow \operatorname{Hom}^\bullet_R(A, I)$ are quasi-isomorphisms. Their cones are, up to a shift, $\operatorname{Hom}^\bullet_R(P, X)$ and $\operatorname{Hom}^\bullet_R(Y, I)$ with acyclic complexes $X$ and $Y$.
:::

## The derived tensor product

Let $A$ be a complex of right $R$-modules and $B$ a complex of left $R$-modules.

::: lemma lem:tdrf-flat (K-projective complexes are flat) {lean="none: the statement uses the tensor product of complexes, which Mathlib does not have"}
Let $P$ be a K-projective complex of right $R$-modules, and let $X$ be an acyclic complex of left $R$-modules. Then $P \otimes_R X$ is acyclic. The same holds with left and right exchanged.
:::

::: proof
For a complex $C$ of abelian groups let $C^+ = \operatorname{Hom}^\bullet_{\mathbb{Z}}(C, \mathbb{Q}/\mathbb{Z})$. As $\mathbb{Q}/\mathbb{Z}$ is injective, $H^n(C^+) \cong \operatorname{Hom}(H^{-n}(C), \mathbb{Q}/\mathbb{Z})$. This is $0$ only if $H^{-n}(C) = 0$. So $C$ is acyclic exactly when $C^+$ is. By part 1 of @thm:chcx-adjunction
$$ (P \otimes_R X)^+ \cong \operatorname{Hom}^\bullet_R(P, X^+) . $$
Here $X^+$ is an acyclic complex of right $R$-modules and $P$ is K-projective, so the right side is acyclic. For a complex $P$ of left $R$-modules use part 2.
:::

::: definition def:tdrf-tensor (Derived tensor product) {lean="none: Mathlib has no the derived tensor product of complexes of modules"}
The **derived tensor product** $A \otimes^{\mathbf{L}}_R B$ is $P \otimes_R B$, where $P \to A$ is a quasi-isomorphism from a K-projective complex of right $R$-modules. It is the value at $A$ of the total derived functor of $- \otimes_R B$ on the left.
:::

The K-projective complexes are an adapted class by @prop:tdrf-classes. By @lem:tdrf-flat a quasi-isomorphism $P' \to B$ with $P'$ K-projective gives quasi-isomorphisms
$$ P \otimes_R B \leftarrow P \otimes_R P' \to A \otimes_R P' . $$ {#eq:tdrf-balance}
So we can resolve either side, and $H^{-n}(A \otimes^{\mathbf{L}}_R B) = \operatorname{Tor}_n^R(A, B)$ for modules. This is @thm:exto-tor-balance in one line.

::: example ex:tdrf-four-six (Two cyclic groups)
Let $A = \mathbb{Z}/4$ and $B = \mathbb{Z}/6$. With $P = (\mathbb{Z} \xrightarrow{4} \mathbb{Z})$ in the degrees $-1$ and $0$, the derived tensor product is $\mathbb{Z}/6 \xrightarrow{4} \mathbb{Z}/6$. The kernel is $\{0, 3\}$ and the cokernel is $\mathbb{Z}/2$. By @thm:dcat-hereditary
$$ \mathbb{Z}/4 \otimes^{\mathbf{L}}_{\mathbb{Z}} \mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2[1] . $$
The tensor product $\mathbb{Z}/4 \otimes \mathbb{Z}/6 = \mathbb{Z}/2$ is only its cohomology in degree $0$.
:::

::: example ex:tdrf-koszul (The origin of the plane)
Let $R = k[x, y]$, and let $x$ and $y$ act on $k$ as $0$. The Koszul complex is a free resolution of $k$. After $k \otimes_R -$ all its differentials are $0$. So as a complex of vector spaces
$$ k \otimes^{\mathbf{L}}_R k \cong k \oplus k^2[1] \oplus k[2] . $$
The ordinary tensor product sees only the first summand (@cor:exto-koszul-tor).
:::

::: algorithm alg:tdrf-tensor (Derived tensor product and derived Hom over the integers)
Input: bounded complexes $A$ and $B$ of finitely generated free groups. Output: the cohomology of $A \otimes^{\mathbf{L}} B$ and of $\mathbf{R}\operatorname{Hom}(A, B)$.

1. Form the matrices of $A \otimes B$ and of $\operatorname{Hom}^\bullet(A, B)$ with @alg:chcx-total.
2. Find the cohomology with @alg:chcx-cohomology.

To get a finitely generated group into the input, take its free resolution with two terms.
:::

## The adjunction

::: theorem thm:tdrf-adjunction (Derived adjunction) {lean="none: the statement uses the derived tensor product of complexes of modules, which Mathlib does not have"}
Let $R$ and $S$ be rings, $M$ a complex of $(S, R)$-bimodules, $N$ a complex of left $R$-modules and $P$ a complex of left $S$-modules. There is a natural isomorphism in $\mathsf{D}(\mathbb{Z})$
$$ \mathbf{R}\operatorname{Hom}_S(M \otimes^{\mathbf{L}}_R N, P) \cong \mathbf{R}\operatorname{Hom}_R(N, \mathbf{R}\operatorname{Hom}_S(M, P)) . $$ {#eq:tdrf-adjunction}
So $M \otimes^{\mathbf{L}}_R -\colon \mathsf{D}(R) \to \mathsf{D}(S)$ is left adjoint to $\mathbf{R}\operatorname{Hom}_S(M, -)$.
:::

::: proof
Choose a quasi-isomorphism $N' \to N$ with $N'$ K-projective and $P \to I$ with $I$ K-injective. By @eq:tdrf-balance the complex $M \otimes_R N'$ of left $S$-modules is $M \otimes^{\mathbf{L}}_R N$. So the left side is $\operatorname{Hom}^\bullet_S(M \otimes_R N', I)$. The complex $\operatorname{Hom}^\bullet_S(M, I)$ of left $R$-modules, with $(rf)(m) = f(mr)$, is $\mathbf{R}\operatorname{Hom}_S(M, P)$. As $N'$ is K-projective, the right side is $\operatorname{Hom}^\bullet_R(N', \operatorname{Hom}^\bullet_S(M, I))$. The two complexes are isomorphic by the map
$$ \Phi(f)(y)(m) = (-1)^{|m||y|}f(m \otimes y) $$ {#eq:tdrf-adjunction-sign}
of @thm:chcx-adjunction. It is natural in $N'$ and $I$. The cohomology in degree $0$ gives the adjoint pair, by part 1 of @prop:tdrf-rhom.
:::

@fig:tdrf-adjunction shows the roles of the three complexes.

::: figure fig:tdrf-adjunction {fig=a10-tdrf-adjunction width=0.95}
The adjunction. The bimodule $M$ stands between the two rings. A morphism out of $M \otimes^{\mathbf{L}}_R N$ is the same as a morphism from $N$ into the complex $\mathbf{R}\operatorname{Hom}_S(M, P)$. Only $N$ and $P$ are resolved, never $M$.
:::

The same argument gives a rule for all adjoint pairs.

::: proposition prop:tdrf-adjoint-pair (Derived adjoint pairs) {lean="none: Mathlib has the adjunction of absolute derived functors, but not derived functors on the bounded above and bounded below derived categories of this form"}
Let $F\colon \mathcal{A} \to \mathcal{B}$ be left adjoint to $G$. Let $\mathcal{A}$ have enough projectives and $\mathcal{B}$ enough injectives. For $A$ in $\mathsf{D}^-(\mathcal{A})$ and $B$ in $\mathsf{D}^+(\mathcal{B})$ there is a natural isomorphism
$$ \operatorname{Hom}_{\mathsf{D}(\mathcal{B})}(\mathbf{L}F(A), B) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(A, \mathbf{R}G(B)) . $$ {#eq:tdrf-adjoint-pair}
:::

::: proof
Take a bounded above complex $P \to A$ of projectives and a bounded below complex $B \to J$ of injectives. The adjunction in each degree is natural and additive, so it respects differentials and homotopies. This gives $\operatorname{Hom}_{\mathsf{K}(\mathcal{B})}(F(P), J) \cong \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, G(J))$. By @thm:dcat-injectives the left side is the group of morphisms in $\mathsf{D}(\mathcal{B})$. By @prop:dcat-hom with @cor:resl-complex-projective the right side is the one in $\mathsf{D}(\mathcal{A})$.
:::

::: check chk:tdrf-hom-tensor
1. Compute $\mathbf{R}\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}/6)$.
2. Let $C$ be a complex of abelian groups. Describe $\mathbb{Z}/n \otimes^{\mathbf{L}}_{\mathbb{Z}} C$ as a cone.
3. Which sign has $\Phi$ in @eq:tdrf-adjunction-sign if $M$ is a bimodule in degree $0$?
:::
